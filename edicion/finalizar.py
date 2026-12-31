from color import *
from dialogo import takes
rows=json.loads(Path('montaje.json').read_text())
def path_for(row):return A/('s'+'_'.join(map(str,row))+'.mp4')
def run(test=False):
 os.chdir(D)
 shots=[path_for(row) for row in rows]
 if not test:
  for r,p in zip(rows,shots):
   if not p.with_suffix('.ok').exists():render(r)
 (A/'lista.txt').write_text('\n'.join("file '"+s.as_posix()+"'" for s in shots))
 cmd=[ff,'-hide_banner','-y','-loglevel','error','-threads','3']
 if test:cmd+=['-i',str(shots[0])]
 else:cmd+=['-f','concat','-safe','0','-i',str(A/'lista.txt')]
 cmd+=['-i','Analisis/marca.png','-i','Analisis/cierre.png','-i','Analisis/mezcla.wav']
 # Protect colored surfaces while lifting diffuse whites and controlling highlights.
 filters="""[0:v]setpts=N/(30*TB),tpad=stop_mode=clone:stop_duration=5.5,
 eq=gamma=1.26:contrast=1.035:brightness=0.01:saturation=0.79:gamma_weight=0.92:enable='between(t,40.5,53.99)+between(t,84.5,91.99)',
 eq=gamma=1.22:saturation=0.91:gamma_b=1.16:gamma_r=0.956:enable='between(t,76.5,84.49)',
 eq=gamma=1.33:saturation=0.31:gamma_b=1.42:gamma_r=0.85:enable='between(t,92,93.99)',
 eq=gamma=1.16:saturation=0.95:enable='between(t,71.5,76.49)+between(t,94,95.99)',
 format=yuv420p[base];
 [base][1:v]overlay=92:1410:enable='lt(t,18.5)+between(t,34.5,40.49)+between(t,65,71.49)+between(t,76.5,84.79)+between(t,104.5,110.49)'[s];
 [s]ass=Entrega/Espanol.ass:fontsdir=Entrega[txt];
 [txt][2:v]overlay=0:0:enable='gte(t,110.5)',fade=t=out:st=115.45:d=0.55[v]""".replace('\n','')
 cmd+=['-filter_complex_threads','2','-filter_complex',filters,'-map','[v]','-map','3:a','-t','5' if test else '116','-c:v','libx264','-threads','3','-preset','veryfast','-crf','16','-pix_fmt','yuv420p','-color_primaries','bt709','-colorspace','bt709','-color_trc','bt709','-c:a','aac','-b:a','256k','-movflags','+faststart','-progress','Analisis/progreso.txt','Analisis/prueba.mp4' if test else 'Entrega/3951_2nd_Ave_SE.mp4']
 sp.run(cmd,check=True)
 if test:
  sp.run([ff,'-v','error','-y','-ss','3.6','-i','Analisis/prueba.mp4','-vf','scale=432:768','-frames:v','1','Analisis/prueba.jpg'],check=True)
if __name__=='__main__':run('test' in sys.argv)
