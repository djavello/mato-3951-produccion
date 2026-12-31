from analizar import *
from PIL import Image,ImageDraw,ImageFont,ImageOps
P=D/'Marca'
logo=Image.open(P/'logo.webp').convert('RGBA')
foto=Image.open(P/'retrato.jpg').convert('RGB')
name='Nombre del agente'
tel='Teléfono'
email='Correo profesional'
def font(sz,style='p'):
 return ImageFont.truetype(str(E/'Poppins-SemiBold.ttf') if style=='p' else 'C:/Windows/Fonts/'+style+'.ttf',sz)
def label(d,xy,t,s,fn='p',color='white',a='lm'):
 d.text(xy,t,font=font(s,fn),anchor=a,fill=color)
def portrait(im,x,y,r):
 mask=Image.new('L',(r*2,r*2))
 ImageDraw.Draw(mask).ellipse((0,0,2*r-1,2*r-1),fill=255)
 im.paste(ImageOps.fit(foto.crop((253,0,838,585)),mask.size),(x-r,y-r),mask)
def brand():
 im=Image.new('RGBA',(840,186))
 d=ImageDraw.Draw(im)
 d.rounded_rectangle((0,0,839,185),radius=32,fill=(9,29,35,231))
 gold='#EDD8AA'
 portrait(im,94,93,74)
 label(d,(187,36),name,29)
 label(d,(188,75),'REALTOR®  ·  MATO REALTY',23,'p',gold)
 label(d,(187,112),tel,30)
 label(d,(188,151),email,26,'segoeui')
 d.line((628,38,628,148),gold,1)
 im.alpha_composite(logo.resize((160,round(160*logo.height/logo.width)),Image.Resampling.LANCZOS),(650,65))
 im.save(A/'marca.png')
 im=Image.new('RGBA',(1080,1920),(9,29,35,220))
 d=ImageDraw.Draw(im)
 im.alpha_composite(logo.resize((336,round(336*logo.height/logo.width)),Image.Resampling.LANCZOS),(372,265))
 portrait(im,540,653,190)
 for y,t,sz,fn,col in [(920,name,53,'p','white'),(1000,'REALTOR®  ·  MATO REALTY',32,'p',gold),(1120,tel,58,'p','white'),(1205,email,44,'segoeui','white'),(1410,'3951 2nd Ave SE',70,'georgia','white'),(1504,'Naples, FL 34117',40,'segoeui','white')]:
  label(d,(540,y),t,sz,fn,col,'mm')
 d.line((413,1300,667,1300),gold,3)
 im.save(A/'cierre.png')
if __name__=='__main__':brand()
