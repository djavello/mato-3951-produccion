from secuencias import *
import csv
def qa():
 p=Y/'3951_2nd_Ave_SE_V2.mp4'
 timeline=json.loads((Y/'Timeline.json').read_text('utf8'))
 cuts=timeline['planos']
 points=[(a['inicio']+a['fin'])/2 for a in cuts]+[112.5]
 frames=np.frombuffer(raw(p,'-an -vf scale=144:256:flags=fast_bilinear -pix_fmt bgr24 -f rawvideo'),np.uint8).reshape(-1,256,144,3)
 print('Frames',len(frames),flush=True)
 def grid(picks,name):
  bars=[]
  for t in picks:
   pic=frames[round(t*30)].copy()
   c.putText(pic,str(round(t,1)),(3,19),0,.44,(0,0,255),1,c.LINE_AA)
   bars.append(pic)
  while len(bars)%6:bars.append(np.zeros_like(bars[-1]))
  c.imwrite(str(A/f'{name}.jpg'),np.vstack([np.hstack(bars[j:j+6]) for j in range(0,len(bars),6)]),[1,93])
 grid(points[:24],'qc2a');grid(points[24:],'qc2b')
 grid([.7,3.1,6.25,11.75,13.24,15.6,17.4,19.1,37.7,39.23,40.25,41.25,67.8,68.86,69.7,71,72.55,79.76,81.75,84.26,86.29,105.57,108,110],'qc2c')
 black=np.where(frames[:-19].max((1,2,3))<20)[0]
 audio=np.frombuffer(raw(p,'-vn -ar 48000 -ac 2 -f f32le'),'<f4')
 stop=np.where(np.max(np.abs(np.diff(frames.astype(np.int16)[:,:,:,1],axis=0)),axis=(1,2))==0)[0]
 check=dict(fotogramas=len(frames),negros_antes_del_fundido=black.tolist(),duracion_audio=len(audio)/96000,pico_dBFS=float(20*np.log10(np.max(abs(audio)))),rms_dBFS=float(20*np.log10(np.sqrt(np.mean(audio*audio)))),muestreo_visual=points,duplicados_muestreo=stop[stop<3314].tolist())
 def norm(b):
  small=c.resize(b,(80,144),interpolation=c.INTER_AREA)
  return c.cvtColor(small,c.COLOR_BGR2GRAY)[:98].flatten()
 correlations=[]
 for t,cut in zip(points,cuts):
  i=cut['id']
  if i==6:
   original=c.VideoCapture(str(V/'Entrada_Blanca_0412.mp4'));original.set(1,round(t*30));ok,img=original.read();original.release()
  elif i==40 and t<83.5:continue
  else:img=c.imread(str(A/f'color{i}.jpg'))
  n=round(30*t)
  a=norm(img)
  r=max(np.corrcoef(a,norm(frames[j]))[0,1] for j in range(n-3,n+4))
  correlations.append(dict(id=i,segundo=round(t,2),correlacion=round(float(r),3)))
 print(check,sorted(correlations,key=lambda v:v['correlacion'])[:4],flush=True)
 check['comparacion']=correlations
 (Y/'Control.json').write_text(json.dumps(check,indent=2))
 for j,t in enumerate(range(0,116,20)):
  sp.run([ff,'-v','error','-y','-ss',str(t),'-i',str(p),'-vn','-t','20','-ar','16000','-ac','1',str(A/f'v2audit{j}.wav')],check=True)
 assert len(frames)==3480 and not len(black) and abs(len(audio)/96000-116)<.05 and check['pico_dBFS']<0
 assert len(set(x['id'] for x in correlations))==38
 assert all(int(row['id']) in set(c['id'] for c in cuts) for row in csv.DictReader((Y/'Cobertura.csv').open(encoding='utf-8-sig')))
if __name__=='__main__':qa()
