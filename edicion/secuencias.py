import movimiento as mo
from prueba_color0412 import *
from finalizar import rows,path_for
from blanca import line
from entrada0412 import zoom
Y=V/'Entrega'
Y.mkdir(exist_ok=True)
B=A/'partesV2';B.mkdir(exist_ok=True)
frases=mo.phrases.copy()
def phrase(a,b,d,s,w,col,top='',bottom='',back=False):
 y=-91 if back else 1050
 z=int(back)
 arr=[]
 if top:arr.append((top,4,min(740,66 if len(top)==1 else max(155,len(top)*42)),'w',474,y-131,z))
 arr.append((s,0,w,col,531,y,z))
 if bottom:arr.append((bottom,3,min(740,max(176,len(bottom)*44)),'w',563,y+131,z))
 frases.append((a,b,d,arr))
phrase(9.02,10.6,'L','2.5 acres,',685,'g',back=True)
phrase(10.61,11.82,'U','casa,',478,'y','con su')
phrase(11.83,12.77,'R','nave,',510,'g','con su',back=True)
phrase(12.78,14.42,'L','cercada',742,'y','completamente')
phrase(14.43,15.63,'R','limpia,',583,'g','y',back=True)
phrase(15.64,16.85,'U','para traer',779,'y','solamente')
phrase(16.86,17.53,'R','negocio',640,'g','tu',back=True)
phrase(17.54,18.51,'L','a andar.',646,'y','y empezarlo')
phrase(34.75,36.69,'L','principal',730,'y','La casa','tiene')
phrase(36.7,37.67,'R','tres cuartos,',842,'g',back=True)
phrase(37.68,38.59,'U','dos baños.',785,'y')
phrase(38.6,39.98,'L','muestro.',732,'g','Ven, que te')
phrase(65.14,66.28,'L','nave',462,'y','Una')
phrase(66.29,67.35,'R','limpia,',602,'g',back=True)
phrase(67.36,68.17,'U','amplia,',616,'y')
phrase(68.18,69.72,'L','cualquier',712,'g','para','tipo de')
phrase(69.73,71.27,'R','negocio',688,'y',bottom='que necesites.')
phrase(76.62,78.82,'L','mostrar.',667,'g','Ven, que te voy a')
phrase(81.53,83.46,'R','cocina,',633,'y','Aquí está la')
phrase(83.94,84.85,'U','sala.',456,'g')
phrase(104.72,105.95,'L','sabes.',573,'g','Ya lo')
phrase(105.96,107.54,'R','oportunidad',860,'y','No te pierdas esta')
phrase(107.55,108.78,'L','renta',521,'g','única de',back=True)
phrase(108.79,110.49,'U','Golden Gate,',849,'y','en','Naples.')
mo.phrases=frases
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
@lru_cache(None)
def lut(i):
 x=np.arange(256,dtype=float)/255
 rgb={32:[1.34,1.04,.9],40:[1.066,1.015,.978],34:[1.019,1,1],39:[1.025,1,1]}.get(i,[1,1,1])
 return np.uint8(np.clip(np.stack([255*x**(.80 if i not in (36,42,43,41) else .87)*(1+(k-1)*np.minimum((1-x)*3.2,1)) for k in rgb],1),0,255)).reshape(256,1,3)
def person(b,i,t):
 net.setInput(c.dnn.blobFromImage(b,1/127.5,(192,192),(127.5,)*3,True))
 m=net.forward()[0,1]
 yy=np.where(m>.6)[0]
 head=np.clip(yy.min()*10 if len(yy) else 500,396,643)
 mask=c.resize(c.GaussianBlur(np.uint8(np.clip((m-.17)*1.65,0,1)*255),(3,3),.5),(1080,1920))
 fg=Image.fromarray(c.cvtColor(b,c.COLOR_BGR2RGBA))
 bg=fondo(b) if i==28 else c.resize(c.GaussianBlur(c.resize(exterior(b,24) if i==24 else b,(540,960)),(7,7),1.2),(1080,1920))
 bg=Image.fromarray(c.cvtColor(bg,c.COLOR_BGR2RGBA))
 mo.animate(bg,t,head,1)
 im=Image.composite(fg,bg,Image.fromarray(mask))
 mo.animate(im,t,head,0)
 im.alpha_composite(badge,(92,1400))
 return c.cvtColor(np.asarray(im),c.COLOR_RGBA2BGR)
def caption(b,t):
 for a,z,name in [(29,32.45,'Casa principal'),(58.54,62.35,'La nave'),(79,81.46,'Apartamento en la nave')]:
  if not a<t<z:continue
  fade=min(1,(t-a)/.27,(z-t)/.27)
  m=line(name,92 if len(name)<19 else 78,1,True)
  w,h=m.size
  x=(1080-w)//2;y=round(1110+44*(1-fade))
  roi=b[y:y+h,x:x+w]
  alpha=np.asarray(m)[:,:,None]*(fade/255)
  roi[:]=roi*(1-alpha)+255*alpha
 return b
def make(i,b,t):
 if i in (28,12,41,24):return person(b,i,t)
 if i<12 or i in (23,25,26,27,30):b=exterior(b,i)
 else:b=c.LUT(b,lut(i))
 if i==40 or 84.5<=t<84.9:
  im=Image.fromarray(c.cvtColor(b,c.COLOR_BGR2RGBA))
  mo.animate(im,t,0,0)
  im.alpha_composite(badge,(92,1400))
  b=c.cvtColor(np.asarray(im),c.COLOR_RGBA2BGR)
 return caption(b,t)
def parts():
 t=0
 for n,row in enumerate(rows):
  i=row[0]
  if i not in (29,6):yield n,row,t
  t+=row[2]
def part(n):return B/(f'fix{n:02}.mp4' if n in (4,9) else f'v{n:02}.mp4' if rows[n][0] in (28,12,41,24,40) else f'p{n:02}.mp4')
def encode(p):
 return sp.Popen([ff,'-v','error','-y','-f','rawvideo','-s','1080x1920','-pix_fmt','bgr24','-r','30','-i','-','-an','-c:v','libx264','-crf','15','-preset','veryfast','-threads','3','-pix_fmt','yuv420p',str(p)],stdin=sp.PIPE)
def run(only=None):
 for n,r,t in parts():
  i=r[0];p=part(n)
  if only and i not in only:continue
  if p.with_suffix('.ok').exists():continue
  from color import shot
  cap=c.VideoCapture(str(path_for(r)));enc=encode(p)
  if i==23:fresh=shot(*r[:4],0,0,r[6])
  for k in range(round(r[2]*30)):
   ok,b=cap.read();assert ok
   if i==23:b=next(fresh)
   f=make(i,b,t+k/30)
   if k==round(r[2]*15) or (i in [28,12,24,41,40] and k%30==15):
    c.imwrite(str(B/f'{n}_{k}.jpg'),c.resize(f,(243,432),interpolation=c.INTER_AREA))
   enc.stdin.write(f.tobytes())
  cap.release();enc.stdin.close();assert enc.wait()==0
  p.with_suffix('.ok').touch();print(n,i,flush=True)
if __name__=='__main__':run()
