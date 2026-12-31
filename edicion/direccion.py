from entrada0412 import *
from prueba_color0412 import compose
from functools import lru_cache
T=D/'Tipografia'
dest=V/'Entrada_Golden_Gate_Estates.mp4'
def smooth(u):
 u=max(0,min(1,u));return u*u*(3-2*u)
@lru_cache(None)
def line(text,size,tracking,serif):
 face=ImageFont.truetype(str(next(T.glob('Bodoni*')) if serif else T/'Poppins-Medium.ttf'),size)
 if serif:face.set_variation_by_axes([590,22])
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
 dim=np.exp(-((np.arange(540)-265)/182)**2)[:,None,None]*(.4-.12*settle)*smooth(t/.33)*(1-exit)
 roi[:]=roi*(1-dim)
 im=Image.new('RGBA',(1080,540));dr=ImageDraw.Draw(im)
 progress=smooth((t-.03)/.44)
 wide=round(323*progress*scale)
 y=270+round(69*scale)
 if wide:
  for s in [-1,1]:
   dr.line((cx+12*s,y,cx+s*(12+wide),y),fill='#F6DB9A',width=3)
  dr.polygon([(cx,y-7),(cx+7,y),(cx,y+7),(cx-7,y)],fill='#FFE3A7')
 for text,size,track,serif,dy,start in [('GOLDEN GATE ESTATES',42,7,False,-107,.055),('3951 2nd Ave SE',112,0,True,-9,.105),('Naples, FL 34117',49,2,False,126,.32)]:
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
 shadow=c.GaussianBlur(np.roll(rgba[:,:,3],5,axis=0),(29,29),6).astype('f')[:,:,None]*(.94/255)*(1-exit)
 alpha=rgba[:,:,3:4].astype('f')*((1-exit)/255)
 roi[:]=roi*(1-shadow)*(1-alpha)+rgba[:,:,2::-1]*alpha
 return b
def run():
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
 enc=sp.Popen([ff,'-v','error','-y','-f','rawvideo','-s','1080x1920','-pix_fmt','bgr24','-r','30','-i','-','-i',str(V/'Entrada_0412.mp4'),'-map','0:v','-map','1:a','-c:v','libx264','-crf','15','-preset','veryfast','-threads','3','-pix_fmt','yuv420p','-c:a','copy','-movflags','+faststart',str(dest)],stdin=sp.PIPE)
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
 c.imwrite(str(A/'dirqa.jpg'),np.vstack((np.hstack(pics[:4]),np.hstack(pics[4:]))),[1,95])
 print(dest.stat().st_size,cap.get(5))
if __name__=='__main__':run()
