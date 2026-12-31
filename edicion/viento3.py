from aislar0412 import *
v=np.frombuffer(raw(src(12),'-vn -ar 16000 -ac 2 -f f32le'),'<f4').reshape(-1,2)
print(np.corrcoef(v.T))
for i in range(2):
 a=np.frombuffer(raw(src(12),'-vn -af highpass=f=235,highpass=f=190 -ar 16000 -ac 2 -f f32le'),'<f4').reshape(-1,2)[:,i]
 for j,b in enumerate([a,clean(a)]):
  b=b[96000:128000];save(A/f'w{i}{j}.wav',b*28500/max(abs(b)),16000)
b=np.frombuffer(raw(A/'limpiaV2_12.wav','-ar 16000 -ac 1 -f f32le'),'<f4')[96000:128000];save(A/'wann.wav',b*28500/max(abs(b)),16000)
