from secuencias import *
from marca import portrait,logo,name,tel,email
from blanca import smooth
def rendercard():
 background=Image.new('RGB',(1080,1920),(13,52,56))
 g=ImageDraw.Draw(background)
 for y in range(1920):
  a=y/1920
  g.line((0,y,1080,y),fill=(int(9+8*a),int(56-26*a),int(62-25*a)))
 im=background.convert('RGBA')
 im.alpha_composite(logo.resize((320,round(320*logo.height/logo.width)),Image.Resampling.LANCZOS),(380,215))
 portrait(im,540,591,193)
 def text(s,size,track,serif,y):
  mask=line(s,size,track,serif)
  im.paste((255,255,255,255),((1080-mask.width)//2,y-mask.height//2),mask)
 text(name,53,0,False,868)
 text('REALTOR®  ·  MATO REALTY',30,3,False,946)
 text(tel,67,1,False,1068)
 text(email,40,0,False,1152)
 ImageDraw.Draw(im).line((411,1245,669,1245),'white',2)
 text('GOLDEN GATE ESTATES',34,6,False,1331)
 text('3951 2nd Ave SE',113,1,True,1438)
 text('Naples, FL 34117',43,1,False,1549)
 im.save(B/'tarjeta.png')
 im.convert('RGB').resize((432,768),Image.Resampling.LANCZOS).save(A/'tarjeta2.jpg',quality=95)
 return c.cvtColor(np.array(im),c.COLOR_RGBA2BGR)
def end():
 card=rendercard()
 cap=c.VideoCapture(str(part(len(rows)-1)))
 cap.set(1,179);ok,frame=cap.read();assert ok
 enc=encode(B/'end.mp4')
 for k in range(165):
  if k<14:
   amt=smooth(k/13)
   pic=c.addWeighted(frame,1-amt,card,amt,0)
  elif k>146:pic=c.convertScaleAbs(card,alpha=smooth((164-k)/18))
  else:pic=card
  enc.stdin.write(pic.tobytes())
 enc.stdin.close();assert enc.wait()==0
def join(preview=False):
 dest=Y/('Apertura.mp4' if preview else '3951_2nd_Ave_SE_V2.mp4')
 intro=B/'intro.mp4'
 sp.run([ff,'-v','error','-y','-i',str(V/'Entrada_Blanca_0412.mp4'),'-c:v','copy','-an',str(intro)],check=True)
 paths=[intro]
 for n,row,t in parts():
  if preview and t>=23:break
  assert part(n).with_suffix('.ok').exists(),n
  paths.append(part(n))
 if not preview:
  end();paths.append(B/'end.mp4')
 joinfile=B/'videos.txt'
 joinfile.write_text('\n'.join("file '"+p.name+"'" for p in paths))
 sp.run([ff,'-v','error','-y','-f','concat','-safe','0','-i',str(joinfile),'-i',str(A/'mix_v2.wav'),'-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','256k','-t','25' if preview else '116','-movflags','+faststart',str(dest)],check=True)
 print(dest,dest.stat().st_size)
if __name__=='__main__':
 if 'card' in sys.argv:rendercard()
 else:join('preview' in sys.argv)
