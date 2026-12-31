from marca import *
from PIL import ImageFilter
from functools import lru_cache
T=D/'Tipografia'
net=c.dnn.readNet(str(T/'persona.onnx'))
fonts=[E/'Poppins-SemiBold.ttf',T/'Poppins-Black.ttf',next(T.glob('Bodoni*')),T/'Poppins-Medium.ttf',T/'Poppins-Light.ttf']
@lru_cache(None)
def sprite(s,f,width,col):
 face=ImageFont.truetype(str(fonts[f]),240)
 if f==2:face.set_variation_by_axes([900,30])
 track=[-11,-12,-11,-8,-12][f]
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
# t in, out, text, font, width, colour, x, centre y, behind, direction
items=[
(.25,2.46,'Si estás',3,362,'w',391,-150,1,1),
(.68,2.48,'buscando',1,925,'b',531,-32,1,-1),
(1.13,2.43,'una',0,166,'w',777,86,1,1),
(1.58,2.51,'oportunidad',2,935,'g',533,949,0,-1),
(2.42,4.36,'para',3,211,'w',358,-155,1,1),
(2.77,4.39,'encontrar',1,878,'b',532,-43,1,-1),
(3.26,4.35,'una',0,165,'w',393,795,0,-1),
(3.49,4.38,'casa',1,547,'b',533,892,0,1),
(3.84,4.42,'ideal',2,560,'w',549,1017,0,-1),
(4.29,6.56,'con una',3,400,'w',412,-178,1,-1),
(4.76,6.58,'nave',1,751,'y',535,-45,1,1),
(5.12,6.59,'para tu',0,349,'w',593,858,0,-1),
(5.57,6.62,'negocio',2,822,'g',534,991,0,1),
(6.58,8.02,'este es tu',3,459,'w',448,-201,1,-1),
(7.20,8.06,'lugar',1,725,'b',537,-44,1,1),
(7.93,9.1,'y este es tu',0,506,'w',515,854,0,-1),
(8.35,9.11,'momento',2,886,'w',536,987,0,1)]
items=[
(.24,2.44,'Si estás',3,364,'w',360,-123,1,1),
(.67,2.46,'buscando',1,908,'b',535,-25,1,-1),
(1.12,2.43,'una',0,172,'w',793,59,1,1),
(1.53,2.52,'oportunidad',2,910,'g',535,906,0,-1),
(2.41,4.30,'para',4,159,'w',284,795,0,-1),
(2.78,4.34,'encontrar',0,591,'w',487,881,0,1),
(3.25,4.31,'una',4,122,'w',855,900,0,1),
(3.47,4.36,'casa',0,367,'y',488,983,0,-1),
(3.81,4.39,'ideal',0,269,'y',840,971,0,1),
(4.3,6.58,'con una',4,340,'w',402,-207,1,-1),
(4.74,6.59,'nave',1,752,'g',537,-73,1,1),
(5.15,6.55,'para tu',4,263,'w',776,64,1,-1),
(5.56,6.62,'negocio',0,654,'w',535,907,0,1),
(6.59,8.96,'este es tu',3,403,'w',391,-204,1,-1),
(7.16,8.95,'lugar',1,724,'b',530,-54,1,1),
(7.93,9.1,'y este es tu',3,389,'w',630,868,0,-1),
(8.31,9.15,'momento',2,838,'w',534,985,0,1)]
def paste(im,sp,x,y):
 im.alpha_composite(sp,(round(x-sp.width/2),round(y-sp.height/2)))
def layer(im,t,head,back):
 for a,b,s,f,width,col,x,y,z,direction in items:
  if z!=back or not a<=t<b:continue
  sp=sprite(s,f,width,col)
  u=min(1,(t-a)/.18);v=max(0,1-(b-t)/.105)
  dx=direction*(400*(1-u)**3-475*v**2)
  opacity=min(1,u*2)*(1-v)
  if u<1 or v>0:
   sp=sp.copy()
   if u<.65 or v>.25:
    sp=Image.fromarray(c.blur(np.array(sp),(max(1,int(45*((1-u)**2+v**2))),1)))
   sp.putalpha(sp.getchannel('A').point(lambda q:q*opacity))
  paste(im,sp,x+dx,y+(head+19)*back+12*(1-u)-7*(t-a))
badge=Image.open(A/'marca.png').convert('RGBA')
def frame(k,bgr):
 t=k/30
 im=Image.fromarray(c.cvtColor(bgr,c.COLOR_BGR2RGBA))
 head=np.interp(k,np.arange(0,270,15),[345,350,411,448,475,504,505,505,503,510,515,520,535,550,576,580,590,597])
 if t<9:
  net.setInput(c.dnn.blobFromImage(bgr,1/127.5,(192,192),(127.5,)*3,True))
  mask=net.forward()[0,1]
  mask=c.resize(mask,(1080,1920),interpolation=c.INTER_CUBIC)
  mask=np.uint8(np.clip((mask-.18)*1.75,0,1)*255)
  mask=c.GaussianBlur(mask,(9,9),2)
  small=c.resize(bgr,(360,640),interpolation=c.INTER_AREA)
  soft=c.resize(c.GaussianBlur(small,(9,9),1.75),(1080,1920))
  bg=Image.fromarray(c.cvtColor(c.convertScaleAbs(soft,alpha=.83,beta=2),c.COLOR_BGR2RGBA))
  layer(bg,t,head,1)
  im=Image.composite(im,bg,Image.fromarray(mask))
 layer(im,t,head,0)
 if t<5.6:
  for s,w,y in [('3951 2nd Ave SE',512,1240),('Naples, FL 34117',331,1310)]:
   sp=sprite(s,0,w,'w').copy()
   fade=max(0,min(1,(t-.1)*3,(5.6-t)*3))
   sp.putalpha(sp.getchannel('A').point(lambda q:q*fade))
   paste(im,sp,519,y+40*(1-fade))
 im.alpha_composite(badge,(92,1400))
 return im.convert('RGB')
def make(test):
 cap=c.VideoCapture(str(next(A.glob('s29_*.mp4'))))
 if not test:
  enc=sp.Popen([ff,'-v','error','-y','-f','rawvideo','-s','1080x1920','-pix_fmt','rgb24','-r','30','-i','-','-i',str(A/'mezcla.wav'),'-t','9','-c:v','libx264','-crf','16','-preset','veryfast','-threads','3','-pix_fmt','yuv420p','-c:a','aac','-b:a','256k','-movflags','+faststart',str(T/'Eloenia_0412_Capas.mp4')],stdin=sp.PIPE)
 pics=[]
 for k in range(270):
  ok,b=cap.read()
  if test and k not in [33,63,102,125,152,183,228,260]:continue
  f=frame(k,b)
  if test:pics.append(np.array(f.resize((300,533),Image.Resampling.LANCZOS)))
  else:enc.stdin.write(f.tobytes())
 if test:Image.fromarray(np.vstack((np.hstack(pics[:4]),np.hstack(pics[4:])))).save(A/'testtipo.jpg',quality=95)
 else:enc.stdin.close();assert enc.wait()==0
if __name__=='__main__':make('test' in sys.argv)

