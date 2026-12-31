# Un video para otra propiedad

La plantilla genera un MP4 vertical a 30 fps con encuadre centrado, color por ambiente, rampas de velocidad, transiciones radiales y títulos animados. Usa funciones extraídas de los scripts de la V4. Es una base para editar nuevas propiedades. La máscara de persona, los diálogos por palabra, la limpieza neuronal, la marca y la tarjeta de contacto se trabajan aparte en [edicion](../edicion).

## Prueba de 5,30 segundos

Desde la raíz del repositorio en Windows, con Python 3.12 y GitHub CLI instalados, descargar únicamente las tomas 6 y 19. También se pueden descargar desde el [índice de videos](../VIDEOS.md) y colocar en `trabajo/Originales`.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r plantilla/requirements.txt
gh release download v4-media -R djavello/mato-3951-produccion -D trabajo/Originales -p HOVER_20261230_1798688200839.mp4 -p CAM_20261230152455_0423_D.MP4
.\.venv\Scripts\python.exe plantilla/crear.py plantilla/proyecto.json
```

La salida es `plantilla/prueba.mp4`. Se incluyen Poppins SemiBold y su [licencia](OFL.txt). Para otra propiedad, copia proyecto.json, elige una salida nueva y ejecuta crear.py con la ruta del nuevo JSON. Las rutas se resuelven desde el directorio del JSON. Crea previamente la carpeta de salida. El programa protege los archivos existentes.

## Qué cambiar

| Campo | Uso |
|---|---|
| salida | Nombre de MP4, diferente de los originales. |
| planos | Una entrada por toma en el orden del recorrido. |
| archivo, inicio, duracion | Ruta, segundo inicial del original y duración en pantalla. Mínimo de 0,8 s por plano. |
| velocidad, rampa | Velocidad media positiva y amplitud entre −1 y 1 sin incluir los extremos. Una rampa positiva acelera los extremos. Reservar al menos duración × velocidad segundos en la fuente. |
| ambiente | dron, exterior, interior o neutro. Para personas, revisar el color de la piel y el encuadre. |
| luz, cielo | Ajuste de exposición, por defecto 4, y fracción superior para corrección de cielo, por defecto 0,28. Usar 0 para omitir esa corrección inicial. |
| texto, apoyo, color | Dos líneas opcionales de hasta 26 caracteres cada una. Usar blanco, verde o azul como color del texto principal. |
| fuente | Ruta opcional de una fuente TTF para los títulos. |
| musica, voz, barrido | Rutas opcionales a archivos de sonido autorizados. La voz debe estar ya limpia y sincronizada desde el inicio. El barrido se reproduce en cada transición. |
| pico_barrido | Segundo del efecto que debe coincidir con el corte. Por defecto 0,22. |

La prueba predeterminada es silenciosa. La plantilla descarta el sonido de cámara. Para conservar diálogo, preparar la pista de voz aparte. Con voz, la música queda al 23 % de amplitud durante toda la pieza. Para automatización por frase usa [mezcla_v2.py](../edicion/mezcla_v2.py). Comprueba siempre el resultado antes de distribuirlo.

## Edición avanzada

El directorio edicion contiene 33 scripts históricos y dos manifiestos. Empezar por [montaje.json](../edicion/montaje.json) para la selección de tomas, [dialogo.py](../edicion/dialogo.py) para la voz y [marca.py](../edicion/marca.py) para el contacto. Ajustar también las direcciones y los tiempos fijos de los demás scripts. Cada fila de montaje.json contiene ID de toma, entrada, duración, velocidad, indicador de exterior, límite de cielo y amplitud de rampa.

Para trabajar con esos scripts, ejecutar desde edicion y definir REAL_ESTATE_ROOT con el directorio de producción. Por defecto se usa ../trabajo. Colocar logo.webp y retrato.jpg en Marca. En [operación](../OPERACION.md) se describen los demás archivos de trabajo. Algunos programas ejecutan operaciones al importarse y sobrescriben resultados. Usar una copia independiente.

El repositorio incluye las tomas, el código y la guía. La reconstrucción histórica depende además de modelos ONNX, Sherpa ONNX, fuentes adicionales, archivos WAV, referencias, máscaras y cachés locales. No se incluyen las referencias de WhatsApp ni las pistas aisladas. La plantilla ligera no requiere esos recursos.
