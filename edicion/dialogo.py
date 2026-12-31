from limpiar import *
from marca import font
# Original source times, checked against the recorded voices
takes=[
(29,1.55,10.51,0,'Si estás buscando una oportunidad para encontrar una casa ideal con una nave para tu negocio, este es tu lugar y este es tu momento.',[1.92,2.1,2.36,2.79,3.25,4.04,4.42,4.88,5.12,5.48,5.92,6.14,6.38,6.79,7.11,7.27,8.24,8.55,8.73,8.89,9.51,9.65,9.84,9.98,10.09,10.44]),
(28,1.82,11.2,9.07,'2.5 acres, con su casa, con su nave, completamente cercada y limpia, solamente para traer tu negocio y empezarlo a andar.',[2.02,2.88,3.53,3.83,4.02,4.68,4.89,5.06,5.55,6.34,7.23,7.58,8.21,8.84,9.09,9.37,9.52,9.98,10.1,10.62,10.73,11.03]),
(12,2.66,7.64,34.81,'La casa principal tiene tres cuartos, dos baños. Ven, que te muestro.',[2.92,3.09,3.49,4.12,4.69,5.00,5.57,5.86,6.63,6.88,7.02,7.14,7.52]),
(41,2.46,8.78,65.08,'Una nave limpia, amplia, para cualquier tipo de negocio que necesites.',[2.7,3.04,3.69,4.74,5.67,6.01,6.56,6.85,7.04,7.59,7.81,8.45]),
(40,1.61,3.59,76.71,'Ven, que te voy a mostrar.',[1.83,2.13,2.38,2.55,2.8,2.92,3.39]),
(40,7.66,9.49,81.56,'Aquí está la cocina,',[7.88,8.26,8.47,8.66,9.32]),
(40,10.06,10.79,83.96,'sala.',[10.19,10.69]),
(24,1.64,7.36,104.74,'Ya lo sabes. No te pierdas esta oportunidad única de renta en Golden Gate, Naples.',[1.91,2.14,2.35,2.94,3.1,3.23,3.56,3.8,4.39,4.95,5.15,5.62,5.89,6.24,6.63,7.14])]
def timestamp(s,ass=False):
 k=100 if ass else 1000
 q,r=divmod(round(s*k),k)
 return f'0:{q//60:02}:{q%60:02}.{r:02}' if ass else f'00:{q//60:02}:{q%60:02},{r:03}'
def titles():
 ass=r"""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2
ScaledBorderAndShadow: yes
[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Voz,Poppins SemiBold,143,&H00FFFFFF,&H00FFFFFF,&H930B1116,&H53081016,0,0,0,0,100,100,0,0,1,2,4,5,40,40,0,1
Style: Lugar,Poppins SemiBold,81,&H00FFFFFF,&H00FFFFFF,&HA0000000,&H53000000,0,0,0,0,100,100,0,0,1,1.5,3,5,40,40,0,1
[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
 def add(a,b,style,s):
  nonlocal ass
  ass+=f'Dialogue: 0,{timestamp(a,True)},{timestamp(b,True)},{style},,0,0,0,,{s}\n'
 for a,b,txt,y,size in [(.14,5.9,'3951 2nd Ave SE',1255,95),(.35,5.9,'Naples, FL 34117',1340,61),(18.6,22.35,'2.5 acres',1130,108),(29.1,32.32,'Casa principal',1150,90),(58.6,62.36,'La nave',1150,98),(79.03,81.52,'Apartamento en la nave',1160,68)]:
  add(a,b,'Lugar',r'{\blur1.4\fs%d\move(524,%d,524,%d,0,410)\fad(270,290)}'%(size,y+38,y)+txt)
 srt=[];trans=[]
 for i,start,end,dest,line,ts in takes:
  words=line.split()
  assert len(words)+1==len(ts),line
  trans.append(timestamp(dest)+'  '+F[i]['title']+'\n'+line)
  j=0
  while j<len(words):
   k=j+1
   while k<len(words) and (ts[k]-ts[j]<.185 or ts[k+1]-ts[k]<.135) and len(' '.join(words[j:k+1]))<14:k+=1
   w=' '.join(words[j:k])
   a=dest+ts[j]-start;b=dest+min(ts[k],ts[j]+.84)-start
   size=min(145,int(860/font(100).getlength(w)*142))
   add(a,b,'Voz',r'{\pos(528,1014)\blur2\fs%d\fscx95\fscy95\t(0,76,\fscx100\fscy100)\fad(21,23)}'%size+w)
   j=k
  groups={29:[5,10,16,20,25],28:[2,8,12,17,21],12:[4,8,12],41:[4,11],24:[3,8,11,15]}
  j=0
  for k in groups.get(i,[len(words)]):
   a=dest+ts[j]-start;b=dest+ts[k]-start
   srt.append(f'{len(srt)+1}\n{timestamp(a)} --> {timestamp(max(a+.9,b))}\n'+' '.join(words[j:k]))
   j=k
 (E/'Espanol.ass').write_text(ass,encoding='utf-8-sig')
 (E/'Espanol.srt').write_text('\n\n'.join(srt)+'\n',encoding='utf-8-sig')
 (E/'Transcripcion.txt').write_text('\n\n'.join(trans),encoding='utf-8-sig')
def mix():
 sr=48000
 song=next(A.glob('music-116s-*.wav'))
 music=np.frombuffer(raw(song,'-ar 48000 -ac 2 -f f32le'),'<f4').reshape(-1,2).copy()
 voice=np.zeros(len(music),dtype='f')
 env=np.ones(len(voice),dtype='f')
 for i,start,end,dest,line,times in takes:
  af='highpass=f=315,highpass=f=310,highpass=f=295,' if i==12 else 'highpass=f=180,'
  af+='agate=threshold=0.034:ratio=2.4:attack=5:release=140:range=0.15'
  a=np.frombuffer(raw(A/f'voz{i}.wav',f'-af {af} -f f32le'),'<f4')[round(start*sr):round(end*sr)].copy()
  if i==24:a*=np.interp(np.arange(len(a))/sr+start,[7.05,7.21],[1,0])
  if i==12:
   timecode=np.arange(len(a))/sr+start
   high=np.frombuffer(raw(A/f'voz{i}.wav','-af highpass=f=540,highpass=f=520 -f f32le'),'<f4')[round(start*sr):round(end*sr)]
   wind=np.interp(timecode,[7.05,7.23],[0,1])
   a[:]=a*(1-wind)+high*wind
   a*=np.interp(timecode,[2.66,2.89,3,6.15,6.27,6.39,6.47,7.18,7.32,7.53],[0,.15,1,1,.45,.85,1,1,.55,0])
  if i==40 and start>10:a[:7800]*=np.linspace(.05,1,7800)
  a[:1200]*=np.linspace(0,1,1200);a[-2400:]*=np.linspace(1,0,2400)
  a*=(.105 if i==40 and start>10 else .137)/np.sqrt(np.mean(a*a))
  s=round(dest*sr);e=s+len(a)
  voice[s:e]=a
  lo=max(0,s-16000);hi=min(len(env),e+35000)
  env[lo:hi]=np.minimum(env[lo:hi],np.interp(np.arange(lo,hi),[s-16000,s,e,e+35000],[1,.24,.24,1]))
 music*=.106/np.sqrt(np.mean(music**2))
 env[-sr*2:]*=np.linspace(1,0,sr*2)
 env[:7200]*=np.linspace(0,1,7200)
 total=music*env[:,None]+voice[:,None]
 with wave.open(str(A/'previa.wav'),'wb') as w:
  w.setparams((2,2,sr,0,'NONE','NONE'));w.writeframes(np.int16(32000*np.tanh(total)).tobytes())
 sp.run([ff,'-v','error','-y','-i',str(A/'previa.wav'),'-af','alimiter=limit=0.70:attack=5:release=70:level=0:latency=1',str(A/'mezcla.wav')],check=True)
 for i,start in enumerate([0,9,34.5,65,76.5,81.5,104.5]):
  save(A/f'mix{i}.wav',total[int(start*sr):int((start+9)*sr):4,0]*31000,12000)
if __name__=='__main__':titles();mix()
