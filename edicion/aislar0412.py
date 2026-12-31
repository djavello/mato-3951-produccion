from analizar import *
from limpiar import save
sys.path.insert(0,str(D/'sherpa'))
import sherpa_onnx as sh
V=D/'V2'
cfg=sh.OfflineSpeechDenoiserConfig()
cfg.model.gtcrn.model=str(V/'Codigo/gtcrn.onnx')
model=sh.OfflineSpeechDenoiser(cfg)
rate=16000
x=np.frombuffer(raw(src(29),'-vn -af highpass=f=115 -ar 16000 -ac 2 -f f32le'),'<f4').reshape(-1,2)
print(np.std(x,axis=0),np.corrcoef(x.T))
def clean(v):
 v=np.ascontiguousarray(v/np.max(abs(v))*.75,dtype='f')
 y=np.array(model.run(v,rate).samples)
 lag=max(range(-768,769,4),key=lambda d:np.dot(y[38000+d:54000+d],v[38000:54000]))
 print('lag',lag)
 return np.roll(y,-lag)
if __name__=='__main__':
 for name,v in [('medio',x.mean(1)),('izq',x[:,0]),('der',x[:,1])]:
  y=clean(v)
  y=y[24800:168800]
  save(A/f'{name}.wav',y*29000/max(abs(y)),rate)
  print(name,[round(20*np.log10(np.std(y[round(a*rate):round(b*rate)])/np.std(y)),1) for a,b in [(0,.26),(1.36,1.61),(6.32,6.62),(7.74,7.95)]])
