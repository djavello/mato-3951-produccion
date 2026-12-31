from dialogo import *
mix()
p=E/'3951_2nd_Ave_SE.mp4'
q=A/'limitado.mp4'
sp.run([ff,'-v','error','-y','-i',str(p),'-i',str(A/'mezcla.wav'),'-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','256k','-t','116','-movflags','+faststart',str(q)],check=True)
x=np.frombuffer(raw(q,'-vn -ar 48000 -ac 2 -f f32le'),'<f4')
db=float(20*np.log10(np.max(abs(x))))
print(db,len(x)/96000,flush=True)
assert db<0 and abs(len(x)/96000-116)<.01
for j,t in enumerate([0,20,40,60,80,100]):
 sp.run([ff,'-v','error','-y','-i',str(q),'-vn','-ss',str(t),'-t','20','-ar','16000','-ac','1',str(A/f'qa{j}.wav')],check=True)
c=json.loads((E/'Control.json').read_text())
c.update(pico_dBFS=db,rms_dBFS=float(20*np.log10(np.sqrt(np.mean(x*x)))),canales=2)
p.replace(A/'primer_render.mp4')
q.replace(p)
(E/'Control.json').write_text(json.dumps(c,indent=2))
