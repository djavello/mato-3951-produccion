from rampas3 import *
from efectos25 import read,sr,sample,sources
import wave,re
P=A/'cocina4'
m=read(A/'mezcla3.wav').copy()
song=read(next(A.glob('music-116s-*.wav')))
l=40*sr;r=44*sr;t=np.arange(r-l)/sr+40
bed=song[l:r]*(.12/np.sqrt(np.mean(song[32*sr:]**2)))
bed*=np.interp(t,[40.42,40.61,40.94],[.31,.64,1])[:,None]
w=np.interp(t,[40.42,40.53,43.61,43.94],[0,1,1,0])[:,None]
m[l:r]=m[l:r]*(1-w)+np.tanh(bed)*w*(31000/32768)**2
for at,idx,speed,db in [(40.61,1,1.34,-14),(40.59,4,1.28,-18)]:
 start,end,peak=sources[idx]
 v=sample[round(start*sr):round(end*sr)]
 z=np.arange(0,len(v)-1,speed)
 v=np.stack([np.interp(z,np.arange(len(v)),ch) for ch in v.T],1)
 pos=round(sr*(at-(peak-start)/speed))
 v*=10**(db/20)/abs(v).max()
 v*=np.interp((pos+z/speed)/sr,[40.30,40.52,41.1,41.43],[0,1,1,0])[:,None]
 v[-1500:]*=np.linspace(1,0,1500)[:,None]
 m[pos:pos+len(v)]+=v
with wave.open(str(P/'voz.wav'),'wb') as f:
 f.setparams((2,2,sr,0,'NONE','NONE'));f.writeframes(np.int16(32768*m).tobytes())
lines=(R/'list.txt').read_text().splitlines()
lines[10:13]=["file '"+(P/p).as_posix()+"'" for p in ['casa.mp4','19.mp4','21.mp4']]
for short in [True,False]:
 q=P/('clip.txt' if short else 'full.txt');q.write_text('\n'.join(lines[10:13] if short else lines))
 p=Y/('Cocina_V4.mp4' if short else '3951_2nd_Ave_SE_V4.mp4')
 sp.run([ff,'-v','error','-y','-f','concat','-safe','0','-i',str(q),*(['-ss','36.5'] if short else []),'-i',str(P/'voz.wav'),'-t','10' if short else '116','-map','0:v','-map','1:a','-c:v','copy','-af','alimiter=limit=0.79:attack=4:release=72:level=0:latency=1','-c:a','aac','-b:a','256k','-movflags','+faststart',str(p)],check=True)
 v=c.VideoCapture(str(p));print(p,v.get(7),v.get(5),flush=True);assert v.get(7)==(300 if short else 3480);v.release()
sp.run([ff,'-v','error','-y','-ss','36.5','-i',str(p),'-t','10','-vn','-ar','16000','-ac','1',str(A/'corte4.wav')],check=True)
frames=np.frombuffer(sp.check_output([ff,'-v','error','-ss','40','-i',str(p),'-t','5','-vf','scale=144:256','-an','-pix_fmt','bgr24','-f','rawvideo','-']),np.uint8).reshape(-1,256,144,3)
c.imwrite(str(A/'check4.jpg'),np.vstack([np.hstack(frames[l]) for l in [[0,9,14,17,18,21],[28,52,82,104,105,145]]]))
blocks=(Y/'Espanol.srt').read_text('utf-8-sig').strip().split('\n\n')
blocks=[b.split('\n',1)[1].replace('00:00:40,780','00:00:40,600') for b in blocks if 'Ven, que te muestro' not in b]
(Y/'Espanol_V4.srt').write_text('\n\n'.join(str(j+1)+'\n'+b for j,b in enumerate(blocks)),encoding='utf-8-sig')

