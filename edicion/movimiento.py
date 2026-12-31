import capas as m
from capas import *
# Each phrase shares an entrance and exit; its lines settle with a small offset.
phrases=[
(.08,1.32,'L',[('Si',4,70,'w',277,729,0),('estás',0,431,'w',399,826,0),('buscando',0,670,'y',576,946,0)]),
(1.33,2.53,'L',[('una',4,138,'w',238,-134,1),('oportunidad',0,845,'g',524,-29,1)]),
(2.54,4.37,'R',[('para',4,157,'w',310,765,0),('encontrar',0,585,'w',466,847,0),('una',4,130,'w',845,871,0),('casa',0,364,'y',450,952,0),('ideal',0,268,'y',791,953,0)]),
(4.38,5.29,'U',[('con una',4,280,'w',366,-164,1),('nave',0,629,'y',539,-51,1)]),
(5.30,6.64,'L',[('para tu',4,261,'w',363,778,0),('negocio',0,698,'g',528,905,0)]),
(6.65,7.95,'R',[('este es tu',4,304,'w',439,-176,1),('lugar',0,609,'y',532,-45,1)]),
(7.96,9.27,'U',[('y este es tu',4,403,'w',579,815,0),('momento',0,741,'g',528,922,0)])]
def animate(img,t,head,back):
 for a,b,d,grp in phrases:
  if t<a or t>b:continue
  for j,(s,f,w,col,x,y,z) in enumerate(grp):
   if z!=back:continue
   dt=t-a-.012*j
   if dt<0:continue
   u=min(1,dt/.34);v=max(0,1-(b-t)/.145)
   dx=(-1 if d=='L' else 1)*(940*(1-u)**2.75-1060*v*v)
   dy=0
   if d=='U':dy=dx*(-.52 if back else .49);dx=0
   scale=1+.095*(1-u)+.029*np.sin(5*dt)
   im=sprite(s,f,w,col)
   if col!='w':
    ar=np.asarray(im).copy()
    xx=np.arange(ar.shape[1])/ar.shape[1]
    shine=np.exp(-((xx-(dt-.28)*1.79)/.145)**2)
    light=.82*shine[None,:,None]*(ar[:,:,1:2]>100)
    ar[:,:,:3]=ar[:,:,:3]+light*(255-ar[:,:,:3])
    im=Image.fromarray(ar)
   if scale!=1:im=im.resize((round(im.width*scale),round(im.height*scale)),Image.Resampling.BILINEAR)
   blur=int(60*((1-u)**2+v*v))
   if blur>1:im=Image.fromarray(c.blur(np.array(im),(1,blur) if d=='U' else (blur,1)))
   if v or u<.4:im.putalpha(im.getchannel('A').point(lambda q:q*min(1,u*2.5)*(1-v)))
   paste(img,im,x+dx+10*np.sin(4*dt),y+head*z+dy+13*np.cos(dt*4))
m.layer=animate
m.T=T/'Movimiento'
m.T.mkdir(exist_ok=True)
if __name__=='__main__':m.make('test' in sys.argv)
