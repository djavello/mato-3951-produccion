from analizar import *
Y=D/'V2/Entrega'
B=A/'partesV2'
R=A/'partesV3';R.mkdir(exist_ok=True)
dest=Y/'3951_2nd_Ave_SE_V3.mp4'
# corte, dirección horizontal, intensidad
cuts={20.5:(0,.76),22.5:(1,.55),24.5:(0,.52),28.5:(-1,.75),31:(0,.98),34.5:(0,.56),42.5:(0,1),46.5:(1,.68),50:(0,.51),54:(-1,.57),58.5:(0,1),60.5:(0,.47),64.5:(0,.84),73.5:(0,.8),76:(1,.54),81:(0,.46),88.5:(-1,.55),92:(0,.64),96:(0,.71),98:(0,1),102:(1,.71),104.5:(0,.6)}
def burst(b,x,d,p):
 u=(1-abs(x)/10)**2*p
 h,w=b.shape[:2]
 def shift(im,z,dx):
  H,W=im.shape[:2]
  return c.warpAffine(im,np.float32([[z,0,W*((1-z)*.5+dx)],[0,z,H*(1-z)*.48]]),(W,H),borderMode=c.BORDER_REFLECT_101)
 b=shift(b,1+u*(.164 if x<0 else .106),d*u*(-.045 if x<0 else .045))
 if u<.02:return b
 low=c.resize(b,(405,720),interpolation=c.INTER_LINEAR)
 acc=np.zeros(low.shape,np.float32)
 for a in np.linspace(-1,1,13):
  c.accumulate(shift(low,1+a*u*(.12 if not d else .025),a*d*u*.083),acc)
 blur=c.resize(c.convertScaleAbs(acc,alpha=1/13),(w,h))
 mix=min(.93,u*1.58)
 return c.addWeighted(b,1-mix,blur,mix,round(u*u*24))
def render():
 paths=[B/l.split("'")[1] for l in (B/'videos.txt').read_text().splitlines()]
 t=0;out=[]
 for j,path in enumerate(paths):
  cap=c.VideoCapture(str(path));n=round(cap.get(7));a=t/30;t+=n;z=t/30
  if a not in cuts and z not in cuts:out.append(path);cap.release();continue
  p=R/path.name;out.append(p)
  if p.with_suffix('.ok').exists():cap.release();continue
  enc=sp.Popen([ff,'-v','error','-y','-f','rawvideo','-s','1080x1920','-pix_fmt','bgr24','-r','30','-i','-','-an','-c:v','libx264','-crf','15','-preset','veryfast','-threads','5','-pix_fmt','yuv420p',str(p)],stdin=sp.PIPE)
  for k in range(n):
   ok,b=cap.read();assert ok
   if k<10 and a in cuts:b=burst(b,k+.5,*cuts[a])
   if k>=n-10 and z in cuts:b=burst(b,k-n+.5,*cuts[z])
   enc.stdin.write(b.tobytes())
  enc.stdin.close();assert enc.wait()==0;cap.release()
  p.with_suffix('.ok').touch();print(j,a,z,flush=True)
 assert t==3480
 (R/'list.txt').write_text('\n'.join("file '"+p.as_posix()+"'" for p in out))
def mux():
 sp.run([ff,'-v','error','-y','-f','concat','-safe','0','-i',str(R/'list.txt'),'-i',str(A/'mezcla3.wav'),'-map','0:v','-map','1:a','-c:v','copy','-af','alimiter=limit=0.79:attack=4:release=72:level=0:latency=1','-c:a','aac','-b:a','256k','-movflags','+faststart',str(dest)],check=True)
if __name__=='__main__':mux() if 'mux' in sys.argv else render()
