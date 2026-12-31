from analizar import *
from marca import *
import wave
from PIL import ImageFilter
V=D/'V2'
dest=V/'Entrada_0412.mp4'
def mix():
 sr=48000
 music=np.frombuffer(raw(next(A.glob('music-116s-*.wav')),'-ss 15.98 -t 11 -ar 48000 -ac 2 -f f32le'),'<f4').reshape(-1,2).copy()
 voice=np.frombuffer(raw(V/'Eloenia_0412.wav','-ar 48000 -ac 1 -f f32le'),'<f4')
 t=np.arange(len(music))/sr
 env=np.interp(t,[0,.055,1.87,2.08,2.33,8.24,8.47,8.71,10.66,10.87,11],[.25,1,1,.76,.31,.31,.38,.31,.31,.34,0])
 music*=.146/np.sqrt(np.mean(music**2))
 total=music*env[:,None]
 total[2*sr:]+=voice[:,None]
 with wave.open(str(A/'introMix.wav'),'wb') as w:
  w.setparams((2,2,sr,0,'NONE','NONE'));w.writeframes(np.int16(np.tanh(total)*31000).tobytes())
 print('RMS',np.std(voice),np.std(music)*.31)
def card():
 im=Image.new('RGBA',(1080,380))
 d=ImageDraw.Draw(im)
 label(d,(540,125),'Naples',172,'georgia','white','mm')
 label(d,(540,270),'F L O R I D A',48,'p','white','mm')
 for x in [210,740]:d.line((x,270,x+130,270),'#f3ddb3',3)
 sh=Image.new('RGBA',im.size,(4,21,20,0))
 sh.putalpha(im.getchannel('A').filter(ImageFilter.GaussianBlur(12)))
 sh.alpha_composite(im)
 return np.array(sh)[:,:,[2,1,0,3]]
def green(b):
 h,s,v=c.split(c.cvtColor(c.resize(b,(540,960)),c.COLOR_BGR2HSV).astype('f'))
 sat=lambda a:np.clip(a,0,1)
 g=sat((h-10)/11)*sat((80-h)/15)*sat((s-6)/24)*sat((238-v)/52)
 tree=g*sat((138-v)/60)
 h+=g*(53-h)*.80
 s+=g*(68+.39*s)-tree*15
 v+=g*8-tree*7
 v+=18*sat((243-v)/62)*sat((v-15)/72)
 v+=.10*(v-122)*sat((243-v)/65)
 a=c.cvtColor(np.uint8(np.clip(np.stack([h,s,v],2),0,255)),c.COLOR_HSV2BGR)
 return c.addWeighted(b,1,c.resize(c.subtract(a,c.resize(b,(540,960)),dtype=c.CV_16S),(1080,1920)),1.0,0,dtype=c.CV_8U)
def zoom(b,z,xy,blur):
 cx,cy=xy
 def warp(f):
  return c.warpAffine(b,np.float32([[f,0,(1-f)*cx],[0,f,(1-f)*cy]]),(b.shape[1],b.shape[0]),borderMode=c.BORDER_REFLECT_101)
 if blur<.003:return warp(z)
 a=np.zeros(b.shape,'uint16')
 for k in np.linspace(0,blur,7):a+=warp(max(1,z*(1-k)))
 return c.convertScaleAbs(a,alpha=1/7)
def run():
 mix()
 enc=sp.Popen([ff,'-v','error','-y','-f','rawvideo','-s','1080x1920','-pix_fmt','bgr24','-r','30','-i','-','-i',str(A/'introMix.wav'),'-t','11','-c:v','libx264','-crf','15','-preset','veryfast','-threads','3','-pix_fmt','yuv420p','-c:a','aac','-b:a','256k','-movflags','+faststart',str(dest)],stdin=sp.PIPE)
 title=card()
 badge=c.imread(str(A/'marca.png'),-1)
 cap=c.VideoCapture(str(src(6)))
 talk=c.VideoCapture(str(V/'0412_Color_y_voz.mp4'))
 n=int(cap.get(7))
 ids=[]
 for j in range(76):
  u=j/75
  ids.append(round((n-12)*(1-(.35*(1-(1-u)**3)+.31*u+.34*u**5))))
 clips={}
 for i in range(max(ids)+1):
  if i in ids:clips[i]=cap.read()[1]
  else:cap.grab()
 cap.release()
 for j in range(330):
  if j<76:
   u=j/75
   z=1+.19*u+.17*(1-(1-u)**4)+1.75*u**18
   b=zoom(green(clips[ids[j]]),z,(491,660),.005+.205*u**18)
   alpha=np.clip(min((j-2)/9,(62-j)/9),0,1)
   if alpha:
    y=923+int((1-alpha)*50-32*u)
    roi=b[y:y+380]
    m=title[:,:,3:4].astype('f')*(alpha/255)
    roi[:]=roi*(1-m)+title[:,:,:3]*m
  if j>=60:
   ok,f=talk.read();assert ok
   if 72<=j<82:
    k=((82-j)/10)**3
    transition=zoom(f[:1370],1+.052*k,(570,610),.075*k)
    ramp=np.linspace(1,0,160,dtype='f')[:,None,None]
    transition[-160:]=transition[-160:]*ramp+f[1210:1370]*(1-ramp)
    f[:1370]=transition
   if j<75:
    if j>=61:
     roi=b[1400:1586,92:932]
     alpha=badge[:,:,3:4].astype('f')*(min(1,(j-61)/7)/255)
     roi[:]=roi*(1-alpha)+badge[:,:,:3]*alpha
    if j>=72:
     w=(j-71)/4
     b=c.addWeighted(b,1-w,f,w,0)
   else:b=f
  enc.stdin.write(b.tobytes())
 enc.stdin.close();assert enc.wait()==0
 cap=c.VideoCapture(str(dest))
 pics=[]
 for j in range(330):
  ok,b=cap.read();assert ok
  if j in [3,26,57,68,73,79,119,247]:pics.append(c.resize(b,(234,416),interpolation=c.INTER_AREA))
 c.imwrite(str(A/'introqa.jpg'),np.vstack((np.hstack(pics[:4]),np.hstack(pics[4:]))))
 c.imwrite(str(V/'Entrada.jpg'),np.hstack([pics[i] for i in (1,2,5,6)]),[1,96])
 sp.run([ff,'-v','error','-y','-i',str(dest),'-vn','-ac','1','-ar','16000',str(A/'introaudio.wav')],check=True)
if __name__=='__main__':run()
