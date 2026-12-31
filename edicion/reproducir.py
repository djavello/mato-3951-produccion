from dialogo import *
from marca import brand
import shutil
if __name__=='__main__':
 for i in range(-5,44):
  if not (A/f'{i}.json').exists():analyze(i)
 brand()
 if not (A/'sh.rnnn').exists():shutil.copy('sh.rnnn',A/'sh.rnnn')
 for i in (12,28,29,41,24,40):
  clean(i)
  sp.run([ff,'-loglevel','error','-y','-i',f'dry{i}.wav','-af','arnndn=m=sh.rnnn:mix=0.91,equalizer=f=3000:t=q:w=1.2:g=2,acompressor=threshold=0.1:ratio=2.6:attack=9:release=160,loudnorm=I=-16:TP=-2:LRA=8','-ar','48000',f'voz{i}.wav'],cwd=A,check=True)
 titles();mix()
 for script in ['ritmo.py','registro.py','finalizar.py','control.py']:sp.run([sys.executable,script],check=True)
