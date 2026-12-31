from analizar import *
def beats(i,p):
 arr=np.frombuffer(raw(p,'-vn -ac 1 -ar 12000 -f s16le'),'<i2').astype('f')
 s=arr[:len(arr)//120*120].reshape(-1,120)
 a=np.fft.rfft(np.hanning(120)*s)
 z=np.maximum(0,np.diff(np.log(100+np.abs(a)),axis=0)).mean(1)
 z-=z.mean()
 ac=np.array([z[k:]@z[:-k] for k in range(1,151)])/(z@z)
 cand=sorted(range(34,87),key=lambda k:ac[k-1]+.55*ac[2*k-1] if k<=75 else ac[k-1],reverse=True)
 k=cand[0]
 offset=max(range(k),key=lambda b:z[b::k].sum())
 print(i,[(round(6000/b,1),round(float(ac[b-1]),2)) for b in cand[:4]],offset,flush=True)
 events=[round(int(j)/100,2) for j in np.argsort(z)[-75:]]
 return dict(bpm=round(6000/k,1),phase=offset/100,events=sorted(events))
song=next(A.glob('music-116s-*.wav'))
result={'musica':beats('musica',song)}
for i,p in enumerate(data['refs']):
 o=json.loads((A/f'{-i-1}.json').read_text())
 o.pop('quality')
 o.update(beats(i,p))
 result[Path(p).name]=o
(E/'ritmo.json').write_text(json.dumps(result,indent=2))
sp.run([ff,'-v','error','-y','-i',str(song),'-ss','20','-t','6','-ar','16000','-ac','1',str(A/'musica.wav')])
