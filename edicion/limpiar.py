from analizar import *
import wave
def save(p,data,sr):
 with wave.open(str(p),'wb') as w:
  w.setparams((1,2,sr,0,'NONE','NONE'))
  w.writeframes(np.int16(np.clip(data,-32767,32767)).tobytes())
def clean(i):
 wind=i in (12,28,29,24)
 hp=178 if wind else 118
 pcm=np.frombuffer(raw(src(i),f'-vn -ac 1 -af highpass=f={hp},highpass=f={hp},lowpass=f=11000 -ar 48000 -f f32le'),'<f4')
 n=2048
 h=n//4
 win=np.hanning(n)
 buf=np.pad(pcm,n)
 a=np.lib.stride_tricks.sliding_window_view(buf,n)[::h]
 spec=np.fft.rfft(a*win)
 mag=np.abs(spec)
 noise=np.percentile(mag,30,axis=0)
 mask=np.clip(1-1.5*(noise/(mag+1e-6))**1.5,.12,1).astype('f')
 gain=c.GaussianBlur(mask,(7,5),1.25)
 signal=np.zeros_like(buf)
 for k,row in enumerate(np.fft.irfft(spec*gain)):signal[k*h:k*h+n]+=row*win/1.5
 out=signal[n:-n]
 save(A/f'dry{i}.wav',out*30000/max(abs(out)),48000)
 af='equalizer=f=3000:t=q:w=1.2:g=2,acompressor=threshold=0.12:ratio=2.6:attack=9:release=160,loudnorm=I=-16:TP=-2.2:LRA=8'
 sp.run([ff,'-v','error','-y','-i',str(A/f'dry{i}.wav'),'-af',af,'-ar','48000',str(A/f'limpio{i}.wav')],check=True)
 q=np.frombuffer(raw(A/f'limpio{i}.wav','-ar 10000 -f s16le'),'<i2')
 save(A/f'escucha{i}.wav',q,10000)
 print(i,flush=True)
if __name__=='__main__':
 for i in [12,28,29,24,41,40]:clean(i)
