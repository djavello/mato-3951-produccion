import sys,json,time,subprocess as sp,os
from pathlib import Path
D=Path(os.environ.get('REAL_ESTATE_ROOT', '../trabajo')).resolve()
sys.path.insert(0,str(D/'lib'))
import cv2 as c,numpy as np
c.setNumThreads(2)
import imageio_ffmpeg
ff=imageio_ffmpeg.get_ffmpeg_exe()
A=D/'Analisis'
E=D/'Entrega'
data=json.loads(Path('fuentes.json').read_text())
F=data['files']
def src(i):return D/'Originales'/F[i]['title'] if i>=0 else Path(data['refs'][-i-1])
def raw(p,opt):
 return sp.check_output([ff,'-v','error','-threads','4','-i',str(p),*opt.split(),'-'])
def analyze(i):
 p=src(i)
 cap=c.VideoCapture(str(p))
 w,h,f,n=[cap.get(k) for k in (3,4,5,7)]
 cap.release()
 dur=n/f
 fps=10 if i<0 else 5
 x,y=(126,224) if w<h else (224,126)
 a=np.frombuffer(raw(p,f'-an -vf fps={fps},scale={x}:{y}:flags=fast_bilinear -pix_fmt bgr24 -f rawvideo'),np.uint8).reshape(-1,y,x,3)
 g=np.array([c.cvtColor(b,c.COLOR_BGR2GRAY) for b in a])
 sharp=np.array([c.Laplacian(b,c.CV_32F).var() for b in g])
 diff=np.r_[0,np.abs(np.diff(g.astype(float),axis=0)).mean((1,2))]
 lum=g.mean((1,2))
 score=np.log(sharp+1)-diff*.045-abs(lum-135)*.006
 k=min(8,len(g)//4)
 best=int(np.convolve(score,np.ones(k),'valid').argmax())
 picks=np.linspace(.08,.92,6)*len(a)
 strip=np.hstack(a[picks.astype(int)])
 c.putText(strip,str(i),(4,24),0,.7,(0,0,255),2)
 c.imwrite(str(A/f'{i}.jpg'),strip)
 aud=np.frombuffer(raw(p,'-vn -ac 1 -ar 16000 -f s16le'),'<i2').astype(float)
 rms=np.sqrt(np.mean(aud**2))
 if rms>0:
  sp.run([ff,'-loglevel','error','-y','-i',str(p),'-vn','-af','dynaudnorm=f=150:g=5','-ac','1','-ar','16000',str(A/f'{i}.wav')],check=True)
 bpm=None
 if i<0:
  s=aud[:len(aud)//160*160].reshape(-1,160)
  z=np.maximum(0,np.diff(np.log(1+np.abs(np.fft.rfft(s)).reshape(len(s),-1)),axis=0)).mean(1)
  z-=z.mean()
  bpm=round(6000/max(range(34,87),key=lambda k:z[k:]@z[:-k]),1)
 changes=np.where(diff>max(19,np.median(diff)*3))[0]
 obj=dict(width=w,height=h,fps=f,duration=dur,sharpness=float(np.median(sharp)),luma=float(lum.mean()),rms=round(float(rms),2),peakWindow=best/fps,sceneCandidates=(changes/fps).tolist(),estimatedBpm=bpm,sampleRate=fps,quality=score.round(2).tolist())
 (A/f'{i}.json').write_text(json.dumps(obj))
 print(i,round(dur,1),round(rms,1),flush=True)
if __name__=='__main__':
 todo=list(dict.fromkeys([29,28,24,-1,-2,-3,-4,-5,25,26,27,30,*range(44)]))
 for _ in range(800):
  for i in todo.copy():
   p=src(i)
   if (A/f'{i}.json').exists():todo.remove(i);continue
   if p.exists() and (i<0 or p.stat().st_size==F[i]['size']):
    try:analyze(i);todo.remove(i)
    except Exception as e:print(i,str(e),flush=True)
  if not todo:break
  time.sleep(3)
