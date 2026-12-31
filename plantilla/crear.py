"""Montaje vertical con planos, títulos y mezcla opcional. Uso: python crear.py proyecto.json"""
from pathlib import Path
import argparse, json, subprocess, tempfile
import imageio_ffmpeg
from estilo import c, np, Image, grade, exterior, lut, burst, sprite

FF = imageio_ffmpeg.get_ffmpeg_exe()
FPS = 30
c.setNumThreads(2)

def frames(path, clip, count, first, last, face):
    cap = c.VideoCapture(str(path))
    try:
        if not cap.isOpened():
            raise ValueError(f"No se pudo abrir {path}")
        fps = cap.get(c.CAP_PROP_FPS)
        start = round(clip.get("inicio", 0) * fps)
        speed = clip.get("velocidad", 1)
        ramp = clip.get("rampa", .3)
        if start < 0 or speed <= 0 or abs(ramp) >= 1 or fps <= 0:
            raise ValueError("Revisa inicio, velocidad, fps y rampa")
        u = np.arange(count) / count
        ids = np.rint((u + ramp*np.sin(2*np.pi*u)/(2*np.pi))*count*speed*fps/FPS).astype(int)
        if start + ids[-1] >= cap.get(c.CAP_PROP_FRAME_COUNT):
            raise ValueError(f"Falta metraje en {path.name}. Reduce duración o velocidad")
        cap.set(c.CAP_PROP_POS_FRAMES, start)
        pos = -1
        zone = clip["ambiente"]
        idx = {"dron": 6, "exterior": 27, "interior": 19, "neutro": 0}[zone]
        layers = []
        for key, y, width, col in [
            ("apoyo", 820, 540, "w"),
            ("texto", 990, 810, {"azul":"y","verde":"g","blanco":"w"}[clip.get("color","verde")])
        ]:
            word = clip.get(key, "").strip()
            if word:
                if len(word)>26:
                    raise ValueError("Usa frases de hasta 26 caracteres por línea")
                card = sprite(word, str(face), width, col)
                limit = 170 if key=="apoyo" else 280
                if card.height>limit:
                    card = card.resize((round(card.width*limit/card.height),limit),Image.Resampling.LANCZOS)
                layers.append((card, y, key=="texto"))
        for k, target in enumerate(ids):
            while pos<target:
                if not cap.grab():
                    raise ValueError(f"Fin prematuro de {path}")
                pos+=1
            ok, frame = cap.retrieve()
            if not ok:
                raise ValueError(f"No se pudo leer el fotograma {target}")
            h,w = frame.shape[:2]
            cw,ch = min(w,round(h*9/16)),min(h,round(w*16/9))
            x,y = (w-cw)//2,(h-ch)//2
            frame = c.resize(frame[y:y+ch,x:x+cw],(1080,1920))
            if zone!="neutro":
                frame=grade(frame,idx,(zone!="interior",clip.get("luz",4)),clip.get("cielo",.28))
                frame=c.LUT(frame,lut(idx)) if zone=="interior" else exterior(frame,idx)
            if not first and k<10:
                frame=burst(frame,k+.5,0,.9)
            if not last and k>=count-10:
                frame=burst(frame,k-count+.5,0,.9)
            if layers and 4<=k<count-4:
                img=Image.fromarray(c.cvtColor(frame,c.COLOR_BGR2RGBA))
                for card, cy, big in layers:
                    enter=min(1,max(0,(k-4-2*big)/10))
                    leave=min(1,(count-4-k)/7)
                    moving=card.copy()
                    moving.putalpha(card.getchannel("A").point(lambda a:a*enter*leave))
                    dx=round((1-enter)**3*(600 if big else -600))
                    img.alpha_composite(moving,((1080-card.width)//2+dx,cy-card.height//2))
                frame=c.cvtColor(np.array(img),c.COLOR_RGBA2BGR)
            yield frame
    finally:
        cap.release()

def mix(video, cfg, base, lengths, out):
    duration=sum(lengths)/FPS
    args=[FF,"-v","error","-n","-i",str(video)]
    filters, tracks=[],[]
    def layer(kind, offset, volume):
        if not cfg.get(kind):
            return
        i=len(tracks)+1
        args.extend(["-i",str(base/cfg[kind])])
        filters.append(f"[{i}:a]aresample=48000,volume={volume},adelay={max(0,round(offset*1000))}:all=1[a{i}]")
        tracks.append(f"[a{i}]")
    layer("musica",0,.23 if cfg.get("voz") else .7)
    if tracks:
        filters[-1]=filters[-1][:-4]+",afade=t=in:d=1.55[a1]"
    layer("voz",0,1)
    for cut in np.cumsum(lengths)[:-1]:
        layer("barrido",cut/FPS-cfg.get("pico_barrido",.22),.3)
    if tracks:
        filters.append("".join(tracks)+f"amix=inputs={len(tracks)}:normalize=0,apad,atrim=duration={duration},afade=t=out:st={duration-.5}:d=.5,alimiter=limit=0.79:level=0:latency=1[a]".replace("d=.5","d=0.5"))
        args.extend(["-filter_complex",";".join(filters),"-map","0:v","-map","[a]","-c:a","aac","-b:a","256k"])
    subprocess.run(args+["-c:v","copy","-movflags","+faststart",str(out)],check=True)

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("config",type=Path)
    path=parser.parse_args().config.resolve()
    base=path.parent
    cfg=json.loads(path.read_text("utf-8-sig"))
    out=base/cfg["salida"]
    if out.exists():
        raise FileExistsError(f"Elige un nuevo nombre de salida. Ya existe {out}")
    face=base/cfg["fuente"] if cfg.get("fuente") else Path(__file__).with_name("Poppins-SemiBold.ttf")
    clips=cfg["planos"]
    lengths=[round(shot["duracion"]*FPS) for shot in clips]
    if not lengths or min(lengths)<24:
        raise ValueError("Incluye al menos un plano de 0,8 segundos o más por toma")
    with tempfile.TemporaryDirectory(dir=out.parent) as folder:
        tmp=Path(folder)/"video.mp4"
        enc=subprocess.Popen([FF,"-v","error","-f","rawvideo","-s","1080x1920","-pix_fmt","bgr24","-r","30","-i","-","-an","-c:v","libx264","-crf","16","-preset","veryfast","-threads","4","-pix_fmt","yuv420p",str(tmp)],stdin=subprocess.PIPE)
        try:
            for j,(shot,n) in enumerate(zip(clips,lengths)):
                for frame in frames(base/shot["archivo"],shot,n,j==0,j==len(clips)-1,face):
                    enc.stdin.write(frame.tobytes())
        finally:
            enc.stdin.close()
            code=enc.wait()
        if code:
            raise RuntimeError("Falló la codificación del video")
        mix(tmp,cfg,base,lengths,out)
    print(out, sum(lengths), "fotogramas")

if __name__=="__main__":
    main()
