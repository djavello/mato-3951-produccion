from analizar import *
def info(i):return json.loads((A/f'{i}.json').read_text())
def grade(img,i,ext,sky):
 # Separate low-frequency corrections from full-resolution detail
 small=c.resize(img,(180,320),interpolation=c.INTER_LINEAR)
 b,g,r=c.split(small.astype(np.float32))
 y=np.arange(320,dtype='f')[:,None]/320
 sat=lambda z:np.clip(z,0,1)
 l=.299*r+.587*g+.114*b
 mid=sat(l/105)*sat((255-l)/95)
 exp=np.clip((145-info(i)['luma'])*.21,-3,14) if not isinstance(ext,tuple) else ext[1]
 if isinstance(ext,tuple):ext=ext[0]
 delta=(l-116)*.078+(exp+5)*mid-3
 out=[delta+(v-l)*(.14 if ext else .075) for v in (b,g,r)]
 if ext:
  vegetation=sat((g-b-3)/17)*sat((g-r+16)/16)*sat((215-l)/55)
  if i>=12:vegetation*=sat((y-.40)*8)
  out[2]-=vegetation*17
  out[1]+=vegetation*12
  out[0]-=vegetation*4
  if sky:
   clouds=sat((b-r+6)/14)*sat((l-110)/56)*sat((sky-y)*15)*sat((b-g+6)/10)
   strength=clouds*(1-.55*y/sky)*sat((265-l)/42)
   out[0]+=strength*24
   out[1]-=strength*10
   out[2]-=strength*56
 lut=np.uint8(np.clip(c.GaussianBlur(np.stack(out,axis=2),(5,5),1)+128,0,255))
 return c.addWeighted(img,1,c.resize(lut,(1080,1920)),1,-128)
def shot(i,begin,length,speed,ext,sky,accel=0):
 meta=info(i)
 count=round(length*30)
 rate=meta['fps']
 u=np.arange(count)/count
 ramp=u+accel*np.sin(2*np.pi*u)/(2*np.pi)
 ids=np.round(ramp*length*speed*rate).astype(int)
 assert begin+ids[-1]/rate<meta['duration'],(i,begin,ids[-1]/rate)
 exp=np.clip((145-meta['luma'])*.21,-3,14)
 proc=sp.Popen([ff,'-loglevel','error','-threads','3','-ss',str(begin),'-i',str(src(i)),'-an','-vf','scale=1080:1920:flags=bicubic','-frames:v',str(ids[-1]+1),'-pix_fmt','bgr24','-f','rawvideo','-'],stdout=sp.PIPE)
 prev=-1
 try:
  for j,k in enumerate(ids):
   while prev<k:
    buf=proc.stdout.read(1080*1920*3)
    if not buf:raise ValueError((i,k,prev))
    prev+=1
   frame=grade(np.frombuffer(buf,np.uint8).reshape(1920,1080,3),i,(ext,exp),sky)
   if accel and (j<5 or count-j<=5):
    z=int(18*(1-min(j,count-1-j)/5)**2)
    if z:frame=c.resize(frame[z*2:-z*2,z:-z],(1080,1920))
   yield frame
 finally:
  proc.stdout.close()
  proc.wait()
def render(row):
 i,b,t,v,e,s,r=row
 while not (A/f'{i}.json').exists():time.sleep(2)
 dst=A/('s'+'_'.join(map(str,row))+'.mp4')
 if not dst.with_suffix('.ok').exists():
  enc=sp.Popen([ff,'-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30','-i','-','-pix_fmt','yuv420p','-vcodec','libx264','-threads','3','-preset','ultrafast','-crf','14',str(dst)],stdin=sp.PIPE)
  for j,fr in enumerate(shot(*row)):
   if j==round(t*15):c.imwrite(str(A/f'color{i}.jpg'),c.resize(fr,(360,640),interpolation=c.INTER_AREA))
   enc.stdin.write(fr)
  enc.stdin.close()
  assert enc.wait()==0
  dst.with_suffix('.ok').touch()
  print('render',i,flush=True)
 return dst
if __name__=='__main__':
 for row in json.loads(Path(sys.argv[1]).read_text()):render(row)
