from rampas3 import *
from color import grade
from secuencias import lut,encode
P=A/'cocina4';P.mkdir(exist_ok=True)
def video():
 enc=encode(P/'casa.mp4')
 v=c.VideoCapture(str(B/'v10.mp4'))
 for j in range(123):
  ok,b=v.read();assert ok
  if j>=113:b=burst(b,j-122.5,0,1.09)
  enc.stdin.write(b.tobytes())
 v.release();enc.stdin.close();assert enc.wait()==0
 for i,n in [(19,87),(21,90)]:
  enc=encode(P/f'{i}.mp4')
  v=c.VideoCapture(str(src(i)))
  pos=-1
  for k in range(n):
   if i==19:
    # entrada de 3x que se asienta sobre el recorrido
    target=round(3+1.21*k+22*(1-np.exp(-k/5.5)))
   else:target=round(12+1.88*k+5*(k/90)**6)
   while pos<target:assert v.grab();pos+=1
   ok,b=v.retrieve();assert ok
   b=c.LUT(grade(c.resize(b,(1080,1920),interpolation=c.INTER_CUBIC),i,0,0),lut(i))
   if i==19 and k<10:b=burst(b,k+.5,0,1.08)
   if i==21 and k>=80:b=burst(b,k-89.5,1,.68)
   enc.stdin.write(b.tobytes())
  v.release();enc.stdin.close();assert enc.wait()==0
  print(i,flush=True)
if __name__=='__main__':video()
