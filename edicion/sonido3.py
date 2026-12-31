from efectos25 import *
from rampas3 import cuts
from limpiar import save
# recuperar el fondo instrumental original por debajo de la frase
mix=read(A/'mix_v2.wav').copy()
track=read(next(A.glob('music-116s-*.wav')))
track=track*(.12/np.sqrt(np.mean(track[32*sr:]**2)))
l=40*sr;r=42*sr;t=np.arange(r-l)/sr+40
bg=track[l:r]*np.interp(t,[40,41.765,42.27],[.31,.31,1])[:,None]
v=np.arctanh(np.clip(mix[l:r].mean(1)*(32768/31000),-.98,.98))-bg.mean(1)
# suprimir el golpe de viento, preservando las consonantes presentes en la pista
n=1536;h=n//4;win=np.hanning(n);pad=np.pad(v,n)
spec=np.fft.rfft(np.lib.stride_tricks.sliding_window_view(pad,n)[::h]*win)
hz=np.fft.rfftfreq(n,1/sr)
u=(np.arange(len(spec))*h-n//2)/sr+40
atten=np.interp(hz,[0,260,480,900,1650,2450,4100,5600,8000],[.03,.04,.09,.23,.4,.68,.84,.45,.16])
wet=np.interp(u,[41.054,41.10,41.155,41.26,41.39],[0,.06,.78,.98,1])
spec*=1-wet[:,None]*(1-atten)
signal=np.zeros_like(pad)
for k,row in enumerate(np.fft.irfft(spec)):signal[k*h:k*h+n]+=row*win/1.5
v=signal[n:-n]*np.interp(t,[41.29,41.407,41.54,41.68],[1,1,.48,0])
bg*=np.interp(t,[41.42,41.51,41.64,41.83,42],[1,.57,.65,1.13,1])[:,None]
wet=np.interp(t,[41.02,41.06,41.94,42],[0,1,1,0])[:,None]
mix[l:r]=mix[l:r]*(1-wet)+wet*np.tanh(bg+v[:,None])*31000/32768
events=events.copy()
for j,(at,(d,strength)) in enumerate(cuts.items()):
 if at<25:continue
 kind=1 if at in (31,58.5,98) else 4 if at in (42.5,54,64.5,73.5,92,104.5) else 2
 speed=[.98,1.15,.85,1.27,.94][j%5]
 level=(-14 if kind==1 else -18 if kind==4 else -19)+4*(strength-.8)
 if at in (42.5,81,104.5):level-=3
 events.append((at,kind,speed,level,d*.25))
events+=[(31.29,0,1.1,-25,0),(36.5,2,.76,-19,0),(38.86,3,1.12,-20,.14),(39.84,2,.93,-22,-.18),(60.79,0,1.21,-25,0),(67.26,2,.74,-20,-.22),(68.43,3,.96,-21,.15),(69.51,2,.86,-22,0),(71.88,4,1.32,-23,.16),(78.58,4,1.09,-21,0),(81.26,0,1.22,-26,0),(83.71,2,.86,-21,.17),(86.07,3,1.15,-21,-.13),(100,2,1.1,-21,0),(106.14,2,.86,-22,.1),(107.74,3,1.07,-20,-.1),(108.94,4,1.42,-23,0),(110.62,0,.76,-20,0)]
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
print('peak',abs(mix).max())
with wave.open(str(A/'mezcla3.wav'),'wb') as f:
 f.setparams((2,2,sr,0,'NONE','NONE'));f.writeframes(np.int16(31000*mix/max(1,abs(mix).max())).tobytes())
save(A/'revision3.wav',np.concatenate([mix[round(a*sr):round(b*sr):3].mean(1) for a,b in [(36,45),(57,62),(67,74),(97,112)]])*31000,16000)
(Y/'Efectos_V3.json').write_text(json.dumps(dict(rampas=cuts,sonido=sorted(events)),indent=2))


