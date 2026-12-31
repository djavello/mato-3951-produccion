from analizar import *
sys.path.insert(0,str(D/'asr'))
from faster_whisper import WhisperModel
model=WhisperModel(str(D/'small'),device='cpu',compute_type='int8',cpu_threads=3)
for i in dict.fromkeys([29,28,24,25,26,27,30,12,23,40,41,42,43,3,*range(44)]):
 path=A/f'{i}.txt'
 if path.exists():continue
 while not src(i).exists() or src(i).stat().st_size!=F[i]['size']:time.sleep(3)
 pcm=np.frombuffer(raw(src(i),'-vn -ac 1 -ar 16000 -f s16le'),'<i2').astype('float32')
 if not len(pcm):continue
 rms=np.sqrt(np.mean(pcm**2))
 words=[]
 if rms>25:
  segments,_=model.transcribe(pcm/max(1000,np.abs(pcm).max()),language='es',beam_size=2,word_timestamps=True,condition_on_previous_text=False,vad_filter=True,vad_parameters={'min_silence_duration_ms':350})
  for s in segments:
   for w in s.words:words.append([round(w.start,2),round(w.end,2),w.word.strip(),round(w.probability,2)])
 path.write_text(json.dumps(words,ensure_ascii=False),encoding='utf8')
 print(i,int(rms),' '.join(w[2] for w in words),flush=True)
