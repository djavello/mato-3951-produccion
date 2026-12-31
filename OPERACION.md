# Reexportación y control de calidad

## Especificación comprobada del máster V4

| Parámetro | Valor |
|---|---|
| Contenedor | MP4 con inicio rápido |
| Imagen | H.264 progresivo, yuv420p, 1080 × 1920, 9:16 |
| Frecuencia | 30 fps, 3480 fotogramas |
| Duración | 116,00 s |
| Audio | AAC estéreo a 48 kHz, objetivo de 256 kb/s |
| Tasa total observada | 16,775 Mb/s |

## Mapa de producción local

La raíz de producción es `D:\Mayo3951`. Los programas esperan rutas locales y leen archivos relativos desde su directorio de trabajo. Para crear videos nuevos sin el entorno histórico, usa la [plantilla](plantilla/README.md). Las rutas siguientes describen el equipo original. Para regenerar video se necesita el entorno local completo.

| Ubicación dentro de la raíz | Contenido o dependencia |
|---|---|
| Originales | 44 MP4 de origen. La selección utiliza 38 fuentes distintas, incluidas 12 aéreas. |
| lib y sherpa | Entorno Python con OpenCV, NumPy, Pillow, FFmpeg de imageio y sherpa-onnx. |
| Tipografia y Entrega | Fuentes, máscara persona.onnx y recursos de las primeras ediciones. |
| V2/Codigo | Modelo gtcrn.onnx de reducción de ruido. |
| V2/Entrega/Codigo | Copia de programas de producción y manifiestos. |
| Analisis/partesV2 | Clips graduados, presentación v10.mp4 y tarjeta de cierre. |
| Analisis/partesV3 | Clips con rampas y list.txt con el orden de concatenación. |
| Analisis | mezcla3.wav, instrumental original de 116 s, banco de efectos de 10 s y metadatos por toma. |
| Analisis/cocina4 | casa.mp4, 19.mp4, 21.mp4, voz.wav, clip.txt y full.txt. El WAV contiene la mezcla completa. |

## Reconstrucción del último cambio

Antes de ejecutar, respaldar los MP4, el SRT y la carpeta cocina4. Los programas sobrescriben las salidas. Trabajar desde la carpeta de producción con fuentes.json y montaje.json, en el entorno Python original. Verificar el acceso a las fuentes 19 y 21, a las fuentes tipográficas y al modelo de segmentación que se carga durante las importaciones.

```powershell
Set-Location 'D:\Mayo3951\V2\Entrega\Codigo'
python cocina4.py
if ($LASTEXITCODE -ne 0) { throw 'Falló el render de cocina' }
python cierre4.py
if ($LASTEXITCODE -ne 0) { throw 'Falló la exportación' }
```

1. **cocina4.py** conserva los 123 primeros fotogramas de la presentación y vuelve a leer los originales de cocina y encimera. Genera los tres clips nuevos con curvas de velocidad y corrección de color.
2. **cierre4.py** rehace el tramo musical afectado, sustituye las posiciones 10 a 12 de la lista de V3 contando desde cero y concatena sin volver a comprimir el resto de la imagen. Exporta el fragmento, el máster y el SRT corregido.
3. Para editar etapas anteriores, localizar color.py y secuencias.py para imagen, capas.py y movimiento.py para textos, blanca.py para apertura, mezcla_v2.py para locución y música, rampas3.py y sonido3.py para efectos. Los marcadores .ok permiten reutilizar clips. Si se modifica un plano, regenerar su caché y las etapas que dependen de él en una copia de trabajo.

Las instrucciones describen la cadena de producción existente. No se ha probado una reinstalación desde cero. Los archivos Timeline.json, Espanol.ass, Transcripcion.txt, Informe.txt y Efectos_V3.json son históricos. Para V4 consultar full.txt, [montaje](MONTAJE.md), [efectos](EFECTOS.md) y [subtítulos](Espanol_V4.srt).

## Verificación de copias

Ejecutar desde la raíz del repositorio descargado en PowerShell. Las huellas verifican la identidad de los archivos entregados. Una nueva codificación puede producir huellas diferentes.

```powershell
$entrega = 'D:\Mayo3951\V2\Entrega'
Get-Content .\SHA256SUMS | ForEach-Object {
    $esperado, $nombre = $_ -split '  ', 2
    $actual = (Get-FileHash -Algorithm SHA256 -LiteralPath (Join-Path $entrega $nombre)).Hash
    if ($actual -ne $esperado) { throw "Revisar $nombre" }
    Write-Output "Correcto $nombre"
}
```

## Revisión antes de distribuir

- [ ] Confirmar la superficie con la agencia y revisar las condiciones de renta que se mencionan en el anuncio.
- [ ] Reproducir los primeros 25 s en un teléfono. Comprobar la dirección, el inicio gradual de música y el contraste del texto.
- [ ] Escuchar 36,50–46,50 s. «Dos baños» debe terminar completo, sin la invitación ni la ráfaga de viento posterior.
- [ ] Revisar la dicción de «sala» cerca de 86 s. En la toma original la entrada es breve.
- [ ] Confirmar que la aplicación de destino no superponga subtítulos automáticos al texto integrado.
- [ ] Revisar la tarjeta de contacto y confirmar los permisos de imagen, marca y audio para el canal previsto.
- [ ] Conservar la V4 al crear nuevas versiones. Actualizar tiempos, subtítulos, historial y huellas con cada cambio.
