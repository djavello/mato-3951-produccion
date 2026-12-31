from analizar import *
import wave
Y=D/'V2/Entrega'
sr=48000
def read(p):return np.frombuffer(raw(p,'-ar 48000 -ac 2 -f f32le'),'<f4').reshape(-1,2)
sample=read(A/'music-10s-877f75e43f7c.wav')
sources=[(.065,1.17,.12),(2.1,3.87,2.735),(4.22,4.52,4.42),(6.02,6.35,6.14),(8.07,9.29,8.325)]
events=[(.32,0,.86,-21,0), (2.44,1,1.15,-13,0),(3.55,3,1.10,-18,.17),(4.72,2,.82,-20,-.25),(6.53,4,1.28,-22,.12),(8.86,3,.92,-18,-.15),(11.15,2,.65,-17,.2),(14.95,4,1.45,-21,-.14),(17.86,3,1.08,-20,.12),(20.51,1,.91,-12,0),(22.50,4,.97,-16,-.23),(24.5,2,.72,-18,.28)]
def run():
 mix=read(A/'mix_v2.wav')[:25*sr].copy()
 fx=np.zeros_like(mix)
 for at,i,speed,level,pan in events:
  start,end,hit=sources[i]
  v=sample[round(sr*start):round(sr*end)]
  x=np.arange(0,len(v)-1,speed)
  v=np.stack([np.interp(x,np.arange(len(v)),ch) for ch in v.T],axis=1)
  v*=10**(level/20)/abs(v).max()
  v*=np.array([1-max(0,pan),1+min(0,pan)])
  fade=min(len(v)//4,round(.098*sr))
  v[:500]*=np.linspace(0,1,500)[:,None];v[-fade:]*=np.linspace(1,0,fade)[:,None]
  pos=round(sr*(at-(hit-start)/speed))
  fx[pos:pos+len(v)]+=v
 mix+=fx
 mix[-12000:]*=np.linspace(1,0,12000)[:,None]
 print('peak',abs(mix).max())
 with wave.open(str(A/'prueba25.wav'),'wb') as f:
  f.setparams((2,2,sr,0,'NONE','NONE'));f.writeframes(np.int16(31000*mix/max(1,abs(mix).max())).tobytes())
 p=Y/'Apertura_con_efectos.mp4'
 sp.run([ff,'-v','error','-y','-i',str(Y/'Apertura.mp4'),'-i',str(A/'prueba25.wav'),'-map','0:v','-map','1:a','-c:v','copy','-af','alimiter=limit=0.79:attack=4:release=72:level=0:latency=1','-c:a','aac','-b:a','256k','-movflags','+faststart',str(p)],check=True)
 sp.run([ff,'-v','error','-y','-i',str(p),'-vn','-ac','1','-ar','16000',str(A/'escucha25.wav')],check=True)
 print(len(read(p))/sr,p.stat().st_size)
if __name__=='__main__':run()
