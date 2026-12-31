from entrada0412 import *
from prueba_color0412 import compose
from functools import lru_cache
T=D/'Tipografia'
dest=V/'Entrada_Blanca_0412.mp4'
def suave():
 sr=48000
 mus=np.frombuffer(raw(next(A.glob('music-116s-*.wav')),'-ss 15.98 -t 11 -ar 48000 -ac 2 -f f32le'),'<f4').reshape(-1,2).copy()
 voz=np.frombuffer(raw(V/'Eloenia_0412.wav','-ar 48000 -ac 1 -f f32le'),'<f4')
 t=np.arange(len(mus))/sr
 env=np.sin(np.minimum(t/1.55,1)*np.pi/2)**2
 env*=np.interp(t,[0,1.78,2.08,2.33,8.24,8.47,8.71,10.66,10.87,11],[1,1,.76,.31,.31,.38,.31,.31,.34,0])
 total=mus*(.146/np.sqrt(np.mean(mus**2)))*env[:,None]
 total[2*sr:]+=voz[:,None]
 with wave.open(str(A/'entrada_suave.wav'),'wb') as w:
  w.setparams((2,2,sr,0,'NONE','NONE'));w.writeframes(np.int16(np.tanh(total)*31000).tobytes())
def smooth(u):
 u=max(0,min(1,u));return u*u*(3-2*u)
@lru_cache(None)
def line(text,size,tracking,serif):
 face=ImageFont.truetype(str(T/'CormorantGaramond.ttf' if serif else T/'Poppins-Medium.ttf'),size)
 if serif:face.set_variation_by_axes([625])
 im=Image.new('L',(1900,240));d=ImageDraw.Draw(im)
 x=20
 for ch in text:
  d.text((x,166),ch,anchor='ls',font=face,fill=255)
  x+=face.getlength(ch)+tracking
 return im.crop(im.getbbox())
def title(b,j):
 t=j/30
 if t>=7.15:return b
 exit=smooth((t-6.65)/.5)
 settle=smooth((t-1.9)/.65)
 scale=1-.29*settle
 cy=round(1020+233*settle-18*exit)
 cx=round(538-20*settle)
 top=cy-270
 roi=b[top:top+540]
 im=Image.new('RGBA',(1080,540));dr=ImageDraw.Draw(im)
 progress=smooth((t-.03)/.44)
 wide=round(323*progress*scale)
 y=270+round(69*scale)
 if wide:
  for s in [-1,1]:
   dr.line((cx+12*s,y,cx+s*(12+wide),y),fill='white',width=2)
  dr.polygon([(cx,y-6),(cx+6,y),(cx,y+6),(cx-6,y)],fill='white')
 for text,size,track,serif,dy,start in [('GOLDEN GATE ESTATES',42,9,False,-117,.055),('3951 2nd Ave SE',132,1,True,-16,.105),('Naples, FL 34117',51,2,False,120,.32)]:
  u=smooth((t-start)/.46)
  if u<=0:continue
  mask=line(text,size,track,serif)
  w=round(mask.width*scale);h=round(mask.height*scale)
  mask=mask.resize((w,h),Image.Resampling.LANCZOS)
  if u<1:
   v=np.arange(w)/w
   fade=np.clip(2.1*u-1.1*v,0,1)
   mask=Image.fromarray(np.uint8(np.array(mask)*fade))
  x=cx-w//2;yy=round(270+dy*scale-h/2+43*(1-u))
  im.paste((255,255,255,255),(x,yy,x+w,yy+h),mask)
 rgba=np.asarray(im)
 alpha=rgba[:,:,3:4].astype('f')*((1-exit)/255)
 roi[:]=roi*(1-alpha)+255*alpha
 return b
def run():
 suave()
 cap=c.VideoCapture(str(src(6)))
 n=int(cap.get(7))
 ids=[round((n-12)*(1-(.35*(1-(1-u)**3)+.31*u+.34*u**5))) for u in np.arange(76)/75]
 clips={}
 for i in range(max(ids)+1):
  if i in ids:clips[i]=cap.read()[1]
  else:cap.grab()
 cap.release()
 talk=c.VideoCapture(str(next(A.glob('s29_*.mp4'))))
 badge=c.imread(str(A/'marca.png'),-1)
 enc=sp.Popen([ff,'-v','error','-y','-f','rawvideo','-s','1080x1920','-pix_fmt','bgr24','-r','30','-i','-','-i',str(A/'entrada_suave.wav'),'-map','0:v','-map','1:a','-c:v','libx264','-crf','15','-preset','veryfast','-threads','3','-pix_fmt','yuv420p','-c:a','aac','-b:a','256k','-movflags','+faststart',str(dest)],stdin=sp.PIPE)
 for j in range(330):
  if j<75:
   u=j/75
   z=1+.19*u+.17*(1-(1-u)**4)+1.75*u**18
   b=zoom(green(clips[ids[j]]),z,(491,660),.005+.205*u**18)
   if j>=61:
    roi=b[1400:1586,92:932]
    alpha=badge[:,:,3:4].astype('f')*(min(1,(j-61)/7)/255)
    roi[:]=roi*(1-alpha)+badge[:,:,:3]*alpha
  if j>=60:
   ok,frame=talk.read();assert ok
   if j>=72:
    f=c.cvtColor(np.asarray(compose(j-60,frame,False)),c.COLOR_RGB2BGR)
    if j<82:
     k=((82-j)/10)**3
     trans=zoom(f[:1370],1+.052*k,(570,610),.075*k)
     ramp=np.linspace(1,0,160,dtype='f')[:,None,None]
     trans[-160:]=trans[-160:]*ramp+f[1210:1370]*(1-ramp)
     f[:1370]=trans
    if j<75:
     w=(j-71)/4;b=c.addWeighted(b,1-w,f,w,0)
    else:b=f
  enc.stdin.write(title(b,j).tobytes())
 enc.stdin.close();assert enc.wait()==0
 cap=c.VideoCapture(str(dest));pics=[]
 for j in range(330):
  ok,b=cap.read();assert ok
  if j in [10,28,68,78,102,153,210,259]:pics.append(c.resize(b,(270,480),interpolation=c.INTER_AREA))
 c.imwrite(str(A/'blancaqa.jpg'),np.vstack((np.hstack(pics[:4]),np.hstack(pics[4:]))),[1,95])
 sp.run([ff,'-v','error','-y','-i',str(dest),'-ac','1','-ar','16000','-vn',str(A/'blancavoz.wav')],check=True)
 print(dest.stat().st_size,cap.get(5))
if __name__=='__main__':run()
