# MATO Realty · 3951 2nd Ave SE

**Recorrido inmobiliario vertical en español · Golden Gate Estates, Naples · V4**

El anuncio presenta la casa principal, el terreno, la nave y su apartamento. Abre con una toma aérea, alterna la presentación de la agente con recorridos de los espacios y termina con una tarjeta de contacto. La V4 corta después de «dos baños» y entra directamente a la cocina.

> **Antes de publicar** · La voz y el subtítulo 6 indican 2.5 acres. La [ficha consultada](https://www.realtor.com/realestateandhomes-detail/3951-2nd-Ave-SE_Naples_FL_34117_M52062-13926) indicaba 2.84. Confirmar la superficie con la agencia. Si cambia, actualizar la locución, las letras integradas y el SRT en la misma revisión.

## Descargas y reutilización

**[Video final V4](https://github.com/djavello/mato-3951-produccion/releases/download/v4-media/3951_2nd_Ave_SE_V4.mp4)** · [Prueba de cocina](https://github.com/djavello/mato-3951-produccion/releases/download/v4-media/Cocina_V4.mp4) · [44 originales](VIDEOS.md) · [Todos los videos](https://github.com/djavello/mato-3951-produccion/releases/tag/v4-media)

Para un proyecto nuevo, empieza con la [plantilla configurable](plantilla/README.md). Para revisar la producción de esta propiedad, consulta los [33 scripts de edición](edicion) y el [índice de efectos](EFECTOS.md).

Los MP4 se descargan desde Releases por separado del ZIP de código. Para obtener todos los originales con GitHub CLI desde la raíz del proyecto, ejecuta

```powershell
gh release download v4-media -R djavello/mato-3951-produccion -D trabajo/Originales -p 'CAM_*' -p 'HOVER_*'
```

[Huellas SHA-256 de los originales](ORIGINALES.sha256)

## Archivos de entrega

Los videos se guardan en Windows en `D:\Mayo3951\V2\Entrega`. La carpeta se llama V2 por motivos históricos. Usar el sufijo **V4** para elegir la edición vigente.

| Archivo | Uso |
|---|---|
| `3951_2nd_Ave_SE_V4.mp4` | Máster vertical de 1 min 56 s, 243 247 431 bytes |
| `Cocina_V4.mp4` | Revisión de diez segundos, desde 00:36,50 hasta 00:46,50 |
| [Espanol_V4.srt](Espanol_V4.srt) | 21 subtítulos editables en español. El video ya lleva texto animado integrado |
| [SHA256SUMS](SHA256SUMS) | Huellas para comprobar las tres copias locales |

## Guía de lectura

- [Montaje plano a plano](MONTAJE.md) · tiempos, identificadores y archivos intermedios.
- [Dirección visual y sonido](ESTILO.md) · color, jerarquía tipográfica, capas y mezcla.
- [Hoja de efectos](EFECTOS.md) · 50 acentos sonoros y 22 transiciones con rampa.
- [Reexportación y control](OPERACION.md) · dependencias, reconstrucción desde la V3 local y pruebas.

## Historial de edición

| Versión | Decisiones |
|---|---|
| V1 | Primer armado del recorrido y selección de fuentes. |
| V2 | Apertura aérea con dirección blanca, música progresiva, voz filtrada, vegetación y cielo corregidos, interiores aclarados y composición por capas. |
| V3 | Se extendieron los sonidos de la prueba de 25 s al resto del montaje y se añadió desenfoque en las aceleraciones. Se conservaba la frase con viento. |
| V4 | Se eliminó «Ven, que te muestro» del audio y de los textos de la casa. Se adelantó la cocina 1,90 s y se amplió la encimera. Desde 46,50 s continúa el montaje anterior. |

Los originales y el máster son de acceso público e incluyen el audio grabado y la información comercial visible. La disponibilidad de los archivos no concede derechos sobre la imagen, la voz, la marca ni la música. Para nuevas campañas utiliza material autorizado.
