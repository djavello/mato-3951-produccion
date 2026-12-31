from finalizar import *
import csv,shutil
folder='https://github.com/djavello/mato-3951-produccion/releases/download/v4-media/'
labels=['Canal y casa','Cubierta de la nave','Ambas construcciones','Frente de la nave','Acceso y construcciones','Camino de entrada','Vista elevada del lote','Giro sobre el terreno','Vista general','Límite del canal','Panorámica de salida','Acceso desde la calle','Invitación a la casa','Baño','Dormitorio','Pasillo y dormitorio','Ducha','Dormitorio','Sala','Cocina y distribución','Pasillo','Encimera','Garaje','Puerta y fachada','Cierre comercial','Lateral de la casa','Acceso cubierto','Vista lateral','Presentación 2','Presentación 1','Exterior de nave','Habitación superior','Habitación superior','Planta superior','Sala y acceso al baño','Baño','Salida hacia la nave','Habitación','Habitación','Sala y escalera','Entrada y cocina del apartamento','Presentación de la nave','Interior de nave','Acceso e interior de nave']
def cat(i):
 if i<12:return 'Drone'
 if i in (12,23,24,25,26,27,28,29,30,41,43):return 'Exterior o acceso'
 if i in (22,36,40):return 'Umbral o transición'
 if i==42:return 'Nave'
 return 'Casa principal' if i<=21 else 'Apartamento'
cuts=[]
t=0
for r in rows:
 i,b,l,v,e,s,ramp=r
 cuts.append(dict(id=i,archivo=F[i]['title'],plano=labels[i],inicio=t,fin=t+l,entrada=b,salida=round(b+l*v,3),segundos=l,velocidad_media=v,rampa=ramp,verde=e,cielo=s))
 t+=l
assert t==110.5 and [x['id'] for x in (cuts[0],cuts[1],cuts[-1])]==[29,28,24]
timeline=dict(formato='1080x1920 H264 30p',duracion=116,unidad='segundos',fuente=folder,planos=cuts,cierre=dict(inicio=110.5,fin=116,fondo='Último fotograma del cierre de Eloenia'),musica=dict(pista=next(A.glob('music-116s-*.wav')).name,bpm=120,inicio=0,fin=116),voz=[dict(id=i,entrada=a,salida=b,inicio=d,fin=d+b-a,texto=line,marcas_originales=ts) for i,a,b,d,line,ts in takes],rotulos='Espanol.ass')
(E/'Timeline.json').write_text(json.dumps(timeline,indent=2,ensure_ascii=False),encoding='utf8')
skips={15:'Giro hacia pared y diálogo incidental de rodaje',18:'Paneo corto sobre paredes, se prioriza la distribución visible en la cocina',20:'Pasillo sin vista de estancia',31:'Segundo ángulo de zona superior con dominante cálida',37:'Giro hacia estantes y armario',38:'Ventana con contraluz y dominante cálida'}
reg=[]
for i,f in enumerate(F):
 o=info(i)
 points=[c for c in cuts if c['id']==i]
 spans=lambda key:' | '.join(str(c[key]) for c in points)
 assert src(i).stat().st_size==f['size']
 reg.append(dict(id=i,nombre=f['title'],carpeta=folder,enlace=f['url'],bytes=f['size'],categoria=cat(i),contenido=labels[i],duracion=round(o['duration'],3),resolucion=f"{int(o['width'])}x{int(o['height'])}",fps=o['fps'],nitidez_relativa=round(o['sharpness'],2),luminancia=round(o['luma'],2),rms=o['rms'],entrada=spans('entrada'),salida=spans('salida'),inicio_final=spans('inicio'),fin_final=spans('fin'),uso=sum(c['segundos'] for c in points),exclusion='' if points else skips[i]))
def table(name,records):
 with (E/name).open('w',encoding='utf-8-sig',newline='') as f:
  w=csv.DictWriter(f,fieldnames=records[0].keys());w.writeheader();w.writerows(records)
table('Inventario.csv',reg)
mandatory=[r for r in reg if r['categoria'] in ['Drone','Exterior o acceso','Umbral o transición']]
assert all(r['uso']>0 for r in mandatory)
table('Cobertura.csv',mandatory)
print('Fuentes, usos, planos, cobertura',len(reg),len(set(c['id'] for c in cuts)),len(cuts),len(mandatory))
P=E/'Codigo';P.mkdir(exist_ok=True)
for n in ['analizar.py','voz.py','color.py','limpiar.py','dialogo.py','marca.py','finalizar.py','registro.py','fuentes.json','montaje.json','control.py','reproducir.py']:
 if Path(n).exists() and Path(n).resolve()!=(P/n).resolve():shutil.copy(n,P/n)
shutil.copy(A/'sh.rnnn',P/'sh.rnnn')
refs=[dict(archivo=str(p),uso='Montaje',duracion=info(-k-1)['duration'],fps=info(-k-1)['fps'],ancho=info(-k-1)['width'],alto=info(-k-1)['height']) for k,p in enumerate(data['refs'])]
refs.append(dict(archivo=str(D/'referencias/tipo.mp4'),uso='Subtítulos',duracion=24.704,fps=29.97,ancho=478,alto=850))
table('Referencias.csv',refs)
