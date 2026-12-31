from functools import lru_cache
import cv2 as c, numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
def grade(img,i,ext,sky):
 # Separate low-frequency corrections from full-resolution detail
 small=c.resize(img,(180,320),interpolation=c.INTER_LINEAR)
 b,g,r=c.split(small.astype(np.float32))
 y=np.arange(320,dtype='f')[:,None]/320
 sat=lambda z:np.clip(z,0,1)
 l=.299*r+.587*g+.114*b
 mid=sat(l/105)*sat((255-l)/95)
 exp=ext[1]
 if isinstance(ext,tuple):ext=ext[0]
 delta=(l-116)*.078+(exp+5)*mid-3
 out=[delta+(v-l)*(.14 if ext else .075) for v in (b,g,r)]
 if ext:
  vegetation=sat((g-b-3)/17)*sat((g-r+16)/16)*sat((215-l)/55)
  if i>=12:vegetation*=sat((y-.40)*8)
  out[2]-=vegetation*17
  out[1]+=vegetation*12
  out[0]-=vegetation*4
  if sky:
   clouds=sat((b-r+6)/14)*sat((l-110)/56)*sat((sky-y)*15)*sat((b-g+6)/10)
   strength=clouds*(1-.55*y/sky)*sat((265-l)/42)
   out[0]+=strength*24
   out[1]-=strength*10
   out[2]-=strength*56
 lut=np.uint8(np.clip(c.GaussianBlur(np.stack(out,axis=2),(5,5),1)+128,0,255))
 return c.addWeighted(img,1,c.resize(lut,(1080,1920)),1,-128)
def exterior(b,i):
 h,s,v=c.split(c.cvtColor(c.resize(b,(360,640)),c.COLOR_BGR2HSV).astype('f'))
 y=np.arange(640,dtype='f')[:,None]/640
 sat=lambda u:np.clip(u,0,1)
 g=sat((h-12)/13)*sat((81-h)/17)*sat((s-12)/27)*sat((235-v)/52)
 if i==9:g=sat((h-7)/10)*sat((81-h)/17)*sat((s-8)/18)*sat((232-v)/45)
 if i==23:g*=0
 if i>=12:g*=sat((y-.5)*7) if i!=5 else 1
 trees=g*sat((142-v)/50)
 h+=g*(51-h)*.66;s+=g*(39+.15*s)-trees*13
 v+=g*5-trees*6+10*sat((235-v)/65)*sat((v-15)/75)
 sky=sat((.35-y)*9)*sat((h-82)/14)*sat((132-h)/15)*sat((v-100)/70)
 if i in [0,1,6,7,23,30,43]:sky*=0
 h+=sky*(103-h)*.7
 s+=sky*(112-s)*.44
 a=c.cvtColor(np.uint8(np.clip(np.stack([h,s,v],2),0,255)),c.COLOR_HSV2BGR)
 diff=c.subtract(a,c.resize(b,(360,640)),dtype=c.CV_16S)
 return c.addWeighted(b,1,c.resize(c.GaussianBlur(diff,(5,5),.8),(1080,1920)),1,0,dtype=c.CV_8U)
@lru_cache(64)
def lut(i):
 x=np.arange(256,dtype=float)/255
 rgb={32:[1.34,1.04,.9],40:[1.066,1.015,.978],34:[1.019,1,1],39:[1.025,1,1]}.get(i,[1,1,1])
 return np.uint8(np.clip(np.stack([255*x**(.80 if i not in (36,42,43,41) else .87)*(1+(k-1)*np.minimum((1-x)*3.2,1)) for k in rgb],1),0,255)).reshape(256,1,3)
def burst(b,x,d,p):
 u=(1-abs(x)/10)**2*p
 h,w=b.shape[:2]
 def shift(im,z,dx):
  H,W=im.shape[:2]
  return c.warpAffine(im,np.float32([[z,0,W*((1-z)*.5+dx)],[0,z,H*(1-z)*.48]]),(W,H),borderMode=c.BORDER_REFLECT_101)
 b=shift(b,1+u*(.164 if x<0 else .106),d*u*(-.045 if x<0 else .045))
 if u<.02:return b
 low=c.resize(b,(405,720),interpolation=c.INTER_LINEAR)
 acc=np.zeros(low.shape,np.float32)
 for a in np.linspace(-1,1,13):
  c.accumulate(shift(low,1+a*u*(.12 if not d else .025),a*d*u*.083),acc)
 blur=c.resize(c.convertScaleAbs(acc,alpha=1/13),(w,h))
 mix=min(.93,u*1.58)
 return c.addWeighted(b,1-mix,blur,mix,round(u*u*24))
@lru_cache(64)
def sprite(s,f,width,col):
 face=ImageFont.truetype(str(f),240)
 if f==2:face.set_variation_by_axes([900,30])
 track=-11
 im=Image.new('L',(4500,490));d=ImageDraw.Draw(im);x=45
 for ch in s:
  d.text((x,316),ch,font=face,fill=255,anchor='ls');x+=face.getlength(ch)+track
 im=im.crop(im.getbbox());im=im.resize((width,round(im.height*width/im.width)),Image.Resampling.LANCZOS)
 w,h=im.size
 alpha=Image.new('L',(w+100,h+100));alpha.paste(im,(50,50))
 base=Image.new('RGBA',alpha.size,(8,20,31,0))
 shadow=Image.new('L',alpha.size);shadow.paste(im,(50,60))
 base.putalpha(shadow.filter(ImageFilter.GaussianBlur(9)).point(lambda a:a*(.94 if f==2 else .66)))
 cols={'w':[(255,255,255)]*3,'b':[(0,155,255),(0,126,255),(0,197,255)],'g':[(0,247,167),(0,211,89),(66,245,59)],'y':[(255,220,0),(255,170,0),(255,199,0)]}[col]
 y,x=np.indices((h+100,w+100));u=.68*y/(h+100)+.32*x/(w+100)
 if col=='g':
  u=x/(w+100);cols=[(0,245,154),(13,255,126),(244,255,222)]
 if col=='y':
  u=x/(w+100);cols=[(145,255,226),(90,207,255),(38,154,255)]
 rgb=np.uint8(np.stack([np.interp(u,[0,.6,1],v) for v in zip(*cols)],2))
 top=Image.fromarray(rgb);top.putalpha(alpha);base.alpha_composite(top)
 return base

