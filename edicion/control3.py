from rampas3 import *
def preview():
 p=Y/'Detalle_41_V3.mp4'
 q=R/'clip.txt';q.write_text("file 'v10.mp4'\nfile 'p11.mp4'")
 sp.run([ff,'-v','error','-y','-f','concat','-safe','0','-i',str(q),'-ss','36.5','-i',str(A/'mezcla3.wav'),'-t','8','-c:v','copy','-af','afade=in:d=0.1,afade=out:st=7.8:d=0.2','-c:a','aac','-b:a','256k','-movflags','+faststart',str(p)],check=True)
def check():
 mux()
 a=np.frombuffer(raw(dest,'-vn -ar 48000 -ac 2 -f f32le'),'<f4')
 report=dict(seconds=len(a)/96000,peak=float(20*np.log10(abs(a).max())))
 print(report,flush=True)
 frames=np.frombuffer(raw(dest,'-an -vf scale=126:224:flags=fast_bilinear -pix_fmt bgr24 -f rawvideo'),np.uint8).reshape(-1,224,126,3)
 report['frames']=len(frames);report['black']=np.flatnonzero(frames[:-19].max((1,2,3))<20).tolist()
 print(len(frames),len(report['black']))
 for i in [0,1]:
  grid=np.vstack([np.hstack([frames[round(at*30)+k] for k in [-11,-4,-1,0,3,10]]) for at in list(cuts)[i*11:i*11+11]])
  c.imwrite(str(A/f'efx{i}.jpg'),c.resize(grid,(504,1643),interpolation=c.INTER_AREA))
 (Y/'Control_V3.json').write_text(json.dumps(report))
 assert len(frames)==3480 and not report['black'] and abs(report['seconds']-116)<.05 and report['peak']<0
if __name__=='__main__':preview() if 'preview' in sys.argv else check()
