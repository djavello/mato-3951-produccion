from analizar import *
p=E/'3951_2nd_Ave_SE.mp4'
timeline=json.loads((E/'Timeline.json').read_text('utf8'))
points=[(a['inicio']+a['fin'])/2 for a in timeline['planos']]+[112.5]
frames=np.frombuffer(raw(p,'-an -vf scale=144:256:flags=fast_bilinear -pix_fmt bgr24 -f rawvideo'),np.uint8).reshape(-1,256,144,3)
print('Frames',len(frames),flush=True)
def savegrid(picks,name):
 grid=[]
 for t in picks:
  pic=frames[round(t*30)].copy()
  c.putText(pic,str(round(t,1)),(3,19),0,.47,(0,0,255),1,c.LINE_AA)
  grid.append(pic)
 while len(grid)%6:grid.append(np.zeros_like(grid[-1]))
 c.imwrite(str(A/f'{name}.jpg'),np.vstack([np.hstack(grid[j:j+6]) for j in range(0,len(grid),6)]))
savegrid(points[:24],'ver1');savegrid(points[24:],'ver2')
savegrid([.6,3.6,12.99,36.7,68.5,78.6,83,92.7,105,107.2,109.8,114.8],'ver3')
black=np.where(frames[:-18].max((1,2,3))<20)[0]
aud=np.frombuffer(raw(p,'-vn -ar 48000 -ac 1 -f f32le'),'<f4')
check=dict(fotogramas=len(frames),negros_antes_de_fundido=black.tolist(),duracion_audio=len(aud)/48000,pico_dBFS=float(20*np.log10(np.max(abs(aud)))),rms_dBFS=float(20*np.log10(np.sqrt(np.mean(aud*aud)))),muestreo_visual=points)
comparaciones=[]
for t,shot in zip(points,timeline['planos']):
 i=shot['id']
 source=c.imread(str(A/f'color{i}.jpg'))
 if i==40 and t<81.5:continue
 def features(pic):
  grey=c.cvtColor(c.resize(pic,(96,170),interpolation=c.INTER_AREA),c.COLOR_BGR2GRAY)
  return np.vstack((grey[:77,5:90],grey[108:123,5:90])).flatten()
 corr=float(np.corrcoef(features(source),features(frames[round(30*t)]))[0,1])
 comparaciones.append(dict(id=i,segundo=t,correlacion=round(corr,4)))
check['comparacion_con_planos_intermedios']=comparaciones
print('Menor correlación',min(comparaciones,key=lambda r:r['correlacion']),flush=True)
print(len(frames),black,len(aud)/48000,flush=True)
(E/'Control.json').write_text(json.dumps(check,indent=2))
for j,t in enumerate([0,20,40,60,80,100]):
 sp.run([ff,'-v','error','-y','-i',str(p),'-vn','-ss',str(t),'-t','20','-ar','16000','-ac','1',str(A/f'qa{j}.wav')],check=True)
for j,t in enumerate([3.6,43.3,83,93,113]):
 sp.run([ff,'-v','error','-y','-ss',str(t),'-i',str(p),'-frames:v','1','-vf','scale=540:960','-q:v','2',str(A/f'q{j}.jpg')],check=True)
assert len(frames)==3480 and not len(black) and abs(len(aud)/48000-116)<.05
