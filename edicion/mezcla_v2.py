from aislar0412 import *
from dialogo import takes
import wave
out=V/'Entrega'
out.mkdir(exist_ok=True)
def build():
 sr=48000
 song=next(A.glob('music-116s-*.wav'))
 track=np.frombuffer(raw(song,'-ar 48000 -ac 2 -f f32le'),'<f4').reshape(-1,2).copy()
 m=track.copy()
 m[:32*sr]=track[round(15.98*sr):round(47.98*sr)]
 m[:32*sr]*=.146/np.sqrt(np.mean(m[:11*sr]**2))
 m[32*sr:]*=.12/np.sqrt(np.mean(m[32*sr:]**2))
 w=round(.28*sr)
 blend=np.linspace(0,1,w)[:,None]
 m[32*sr-w:32*sr]=m[32*sr-w:32*sr]*(1-blend)+m[32*sr:32*sr+w]*0+track[32*sr-w:32*sr]*blend*.12/np.sqrt(np.mean(track**2))
 env=np.ones(len(m),dtype='f')
 voice=np.zeros(len(m),dtype='f')
 for i,begin,end,dest,line,ts in takes:
  dest+=2 if i!=24 else 0
  if i==29:
   a=np.frombuffer(raw(V/'Eloenia_0412.wav','-ar 48000 -ac 1 -f f32le'),'<f4')
  else:
   p=A/f'limpiaV2_{i}.wav'
   if not p.exists():
    x=np.frombuffer(raw(src(i),'-vn -af highpass=f=125 -ar 16000 -ac 1 -f f32le'),'<f4')
    y=clean(x)
    save(p,y*30500/max(abs(y)),16000)
   a=np.frombuffer(raw(p,'-af highpass=f=85,equalizer=f=295:t=q:w=1:g=1.4,equalizer=f=3200:t=q:w=1:g=1.5,acompressor=threshold=0.085:ratio=2:attack=12:release=105 -ar 48000 -ac 1 -f f32le'),'<f4')[round(begin*sr):round(end*sr)].copy()
   if i==12 or begin>10:
    consonants=np.frombuffer(raw(src(i),'-vn -ac 1 -af highpass=f=2200,highpass=f=1850 -ar 48000 -f f32le'),'<f4')[round(begin*sr):round(end*sr)]
    gain=np.interp(np.arange(len(a))/sr+begin,[6.8,7.08,7.46,7.6] if i==12 else [10.06,10.10,10.16,10.24],[0,1,1,0])
    a+=gain*consonants*min(3 if i==12 else 12,.015/max(.00001,np.std(consonants)))
   a[:1440]*=np.linspace(0,1,1440);a[-2400:]*=np.linspace(1,0,2400)
   a*=(.105 if begin>10 else .126)/max(.0001,np.sqrt(np.mean(a*a)))
  l=round(dest*sr);r=l+len(a)
  voice[l:r]=a
  lo=l-12000;hi=r+23040
  env[lo:hi]=np.minimum(env[lo:hi],np.interp(np.arange(lo,hi),[lo,l+3000,r-1200,hi],[1,.31,.31,1]))
 env[:round(sr*1.55)]*=np.sin(np.linspace(0,np.pi/2,round(sr*1.55)))**2
 env[2*sr:11*sr]=np.minimum(env[2*sr:11*sr],.31)
 env[-2*sr:]*=np.linspace(1,0,2*sr)
 m*=env[:,None]
 m+=voice[:,None]
 with wave.open(str(A/'pre2.wav'),'wb') as f:
  f.setparams((2,2,sr,0,'NONE','NONE'));f.writeframes(np.int16(31000*np.tanh(m)).tobytes())
 sp.run([ff,'-v','error','-y','-i',str(A/'pre2.wav'),'-af','alimiter=limit=0.75:attack=5:release=80:level=0:latency=1',str(A/'mix_v2.wav')],check=True)
 for j,t in enumerate([9.9,36,66,78,104]):
  sp.run([ff,'-v','error','-y','-ss',str(t),'-i',str(A/'mix_v2.wav'),'-t','11','-ar','16000','-ac','1',str(A/f'pruebav{j}.wav')],check=True)
if __name__=='__main__':build()
