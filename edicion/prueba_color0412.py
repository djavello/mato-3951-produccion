from movimiento import *
from limpiar import save
V=D/'V2'
out=V/'0412_Color_y_voz.mp4'
def sound():
 pcm=np.frombuffer(raw(A/'medio.wav','-f f32le'),'<f4').copy()
 t=np.arange(len(pcm))/16000
 pcm*=np.interp(t,[0,.26,.32,1.62,1.7,1.97,2.015,6.27,6.35,6.61,6.68,7.63,7.73,7.97,8.02,8.8,8.96],[0,0,1,1,0,0,1,1,0,0,1,1,0,0,1,1,0])
 save(A/'seleccion.wav',pcm*32700,16000)
 af='highpass=f=92,equalizer=f=290:t=q:w=1:g=1.5,equalizer=f=3100:t=q:w=1.15:g=1.6,acompressor=threshold=0.087:ratio=2:attack=12:release=105,loudnorm=I=-16:LRA=6:TP=-2.5'
 sp.run([ff,'-v','error','-y','-i',str(A/'seleccion.wav'),'-af',af,'-ar','48000',str(V/'Eloenia_0412.wav')],check=True)
def fondo(bgr):
 # Work on the background only. Keep changes in hue local to grass and sky.
 a=c.resize(bgr,(540,960),interpolation=c.INTER_AREA)
 h,s,v=c.split(c.cvtColor(a,c.COLOR_BGR2HSV).astype('f'))
 y=np.arange(960,dtype='f')[:,None]/960
 sat=lambda u:np.clip(u,0,1)
 gray=c.cvtColor(a,c.COLOR_BGR2GRAY).astype('f')
 grass=sat((y-.32)*11)*sat((h-9)/10)*sat((80-h)/13)*sat((s-16)/36)*sat((240-v)/48)
 foliage=sat((h-27)/13)*sat((85-h)/20)*sat((s-12)/31)*(1-sat((y-.32)*11))
 sky=sat((.33-y)*12)*sat((gray-117)/64)*sat((a[:,:,0].astype('f')-a[:,:,2]+1)/14)
 sky=c.GaussianBlur(sky,(5,5),.9)
 h+=grass*(51-h)*.82+foliage*(48-h)*.35
 s+=grass*(36+.085*s)+foliage*23
 v+=grass*(-3-.14*(v-130))+foliage*6
 h+=sky*(103-h)*.96
 s+=sky*(np.clip(162-1.75*(gray-175),38,196)-s)*.92
 v+=sky*(249-v)*.75
 hsv=np.stack([h,s,v],axis=2)
 grade=c.cvtColor(np.uint8(np.clip(hsv,0,255)),c.COLOR_HSV2BGR)
 return c.resize(c.GaussianBlur(grade,(9,9),1.65),(1080,1920))
def compose(k,bgr,address=True):
 t=k/30
 net.setInput(c.dnn.blobFromImage(bgr,1/127.5,(192,192),(127.5,)*3,True))
 mask=net.forward()[0,1]
 mask=c.resize(mask,(1080,1920),interpolation=c.INTER_CUBIC)
 mask=c.GaussianBlur(np.uint8(np.clip((mask-.18)*1.75,0,1)*255),(11,11),3)
 im=Image.fromarray(c.cvtColor(bgr,c.COLOR_BGR2RGBA))
 bg=Image.fromarray(c.cvtColor(fondo(bgr),c.COLOR_BGR2RGBA))
 head=np.interp(k,np.arange(0,270,15),[345,350,411,448,475,504,505,505,503,510,515,520,535,550,576,580,590,597])
 animate(bg,t,head,1)
 im=Image.composite(im,bg,Image.fromarray(mask))
 animate(im,t,head,0)
 if address and t<5.6:
  for s,w,y in [('3951 2nd Ave SE',512,1240),('Naples, FL 34117',331,1310)]:
   sp=sprite(s,0,w,'w').copy()
   fade=max(0,min(1,(t-.1)*3,(5.6-t)*3))
   sp.putalpha(sp.getchannel('A').point(lambda q:q*fade))
   paste(im,sp,519,y+40*(1-fade))
 im.alpha_composite(badge,(92,1400))
 return im.convert('RGB')
def render(test):
 cap=c.VideoCapture(str(next(A.glob('s29_*.mp4'))))
 if not test:
  enc=sp.Popen([ff,'-v','error','-y','-f','rawvideo','-s','1080x1920','-pix_fmt','rgb24','-r','30','-i','-','-i',str(V/'Eloenia_0412.wav'),'-t','9','-c:v','libx264','-crf','15','-preset','veryfast','-threads','3','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-movflags','+faststart',str(out)],stdin=sp.PIPE)
 pics=[]
 for k in range(270):
  ok,b=cap.read()
  if test and k not in [19,65,149,236]:continue
  f=compose(k,b)
  if test:pics.append(np.array(f.resize((306,544),Image.Resampling.LANCZOS)))
  else:enc.stdin.write(f.tobytes())
 if test:Image.fromarray(np.hstack(pics)).save(A/'colortest.jpg',quality=95)
 else:enc.stdin.close();assert enc.wait()==0
if __name__=='__main__':sound();render('test' in sys.argv)
