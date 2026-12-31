from limpiar import *
a=np.frombuffer(raw(src(12),'-vn -af highpass=f=420,highpass=f=425,highpass=f=370 -ac 1 -ar 16000 -f f32le'),'<f4')[96000:128000]
save(A/'pass41.wav',a*29000/max(abs(a)),16000)
for k in range(30,50):
 b=a[k*640:k*640+640]
 m=abs(np.fft.rfft(b*np.hanning(640)))
 print(round(6+k*.04,2),np.round(20*np.log10([np.linalg.norm(r) for r in np.split(m,[28,60,120])])).astype(int),m.argmax()*25)
