from secuencias import *
import dialogo,csv,shutil
def export():
 timeline=json.loads((E/'Timeline.json').read_text('utf8'))
 old=timeline['planos']
 clips=[]
 for n in [37]+[n for n in range(len(rows)) if rows[n][0]!=6]:
  cut=old[n].copy()
  i=cut['id']
  if i==6:
   v=json.loads((A/'6.json').read_text());length=v['duration']-12/v['fps']
   cut.update(inicio=0,fin=2.5,entrada=round(length,3),salida=0,segundos=2.5,velocidad_media=round(-length/2.5,3),rampa='Inversa, curva polinómica en blanca.py',transicion=[2.4,2.5])
  elif i==29:cut.update(inicio=2.4,fin=11,entrada=1.95,segundos=8.6)
  elif n<37:cut.update(inicio=cut['inicio']+2,fin=cut['fin']+2)
  clips.append(cut)
 assert clips[0]['id']==6 and [c['id'] for c in clips[1:3]]==[29,28] and clips[-1]['id']==24
 for a,b in zip(clips[1:],clips[2:]):assert a['fin']==b['inicio']
 timeline['planos']=clips
 timeline['cierre']['fondo']='Tarjeta de contacto con fundido desde 0418'
 timeline['musica'].update(origen=[[15.98,47.98],[32,116]],fundido_entrada=1.55,atenuacion_voz=.31)
 timeline['rotulos']='Capas.json y scripts de composición. Espanol.ass es una adaptación editable.'
 for v in timeline['voz']:
  if v['id']!=24:v['inicio']+=2;v['fin']+=2
 def write(n,a):(Y/n).write_text(json.dumps(a,indent=2,ensure_ascii=False),encoding='utf8')
 write('Timeline.json',timeline)
 write('Capas.json',dict(campos=['inicio relativo a 0412','fin relativo a 0412','dirección','líneas'],lineas=['texto','fuente','ancho','color','centro x','centro y o desplazamiento','detrás'],desfase=2,bloques=frases))
 for name in ['Inventario.csv','Cobertura.csv']:
  with (E/name).open(encoding='utf-8-sig') as f:reg=list(csv.DictReader(f))
  for rec in reg:
   seg=[c for c in clips if c['id']==int(rec['id'])]
   for k in ['entrada','salida','inicio','fin']:
    rec[k+('_final' if k in ['inicio','fin'] else '')]=' | '.join(str(c[k]) for c in seg)
   rec['uso']=round(sum(c['segundos'] for c in seg),3)
  with (Y/name).open('w',encoding='utf-8-sig',newline='') as f:
   w=csv.DictWriter(f,fieldnames=reg[0].keys());w.writeheader();w.writerows(reg)
 for name in ['Referencias.csv','ritmo.json','Poppins-SemiBold.ttf','OFL.txt']:shutil.copy(E/name,Y/name)
 dialogo.E=Y
 dialogo.takes=[(i,b,e,d+(2 if i!=24 else 0),s,t) for i,b,e,d,s,t in dialogo.takes]
 dialogo.titles()
 ass=Y/'Espanol.ass'
 header=ass.read_text('utf-8-sig').split('Dialogue:')[0]
 def put(a,b,text):
  nonlocal header
  header+=f'Dialogue: 0,{dialogo.timestamp(a,True)},{dialogo.timestamp(b,True)},Voz,,0,0,0,,{text}\n'
 for a,b,d,grp in frases:
  for j,(s,f,w,col,x,y,z) in enumerate(grp):
   y=y+507*z
   size=min(242,max(50,int(141*w/font(100).getlength(s))))
   color={'y':'FFD17B','w':'FFFFFF','g':'80E738'}[col]
   dx={'L':-790,'U':0,'R':790}[d]
   put(a+2+j*.012,min(b+2,110.5),r'{\fs%d\c&H%s&\move(%d,%d,%d,%d,0,320)\fad(100,100)\blur1}'%(size,color,x+dx,y+int(d=='U')*300,x,y)+s)
 ass.write_text(header,encoding='utf-8-sig')
 code=Y/'Codigo';code.mkdir(exist_ok=True)
 for name in ['analizar.py','marca.py','finalizar.py','dialogo.py','limpiar.py','color.py','capas.py','movimiento.py','prueba_color0412.py','aislar0412.py','blanca.py','entrada0412.py','mezcla_v2.py','secuencias.py','cierre_v2.py','entrega_v2.py','verifica_v2.py','montaje.json','fuentes.json','ritmo.py']:
  if Path(name).exists() and (code/name).resolve()!=Path(name).resolve():shutil.copy(name,code/name)
 shutil.copy(V/'Codigo/gtcrn.onnx',code/'gtcrn.onnx')
 print(len(clips),len(set(c['id'] for c in clips)),len(reg))
if __name__=='__main__':export()
