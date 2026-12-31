# Dirección visual y sonido

## Encuadre y color

Trabajar en 1080 × 1920. Abrir con la vista aérea para situar la casa respecto a la nave y al canal. La aproximación termina en la presentación a cámara. Alternar vistas generales, accesos y detalles para que se entienda el recorrido.

| Zona | Tratamiento | Control visual |
|---|---|---|
| Césped | Selección por tono, saturación y brillo en HSV. Acercar tonos amarillentos al verde y moderar la saturación en sombras. | Comparar césped, árboles y piel en el mismo fotograma. |
| Cielo | Ajustar los azules en la parte alta y preservar las zonas luminosas. Se excluyen planos sin cielo útil. | Revisar bordes de tejados y ramas. |
| Cocina y baños | Curvas por canal para elevar medios tonos y neutralizar amarillos. | Comparar armarios, azulejos y techo. Mantener detalle en ventanas. |
| Agente | Separar figura y fondo con la máscara de persona. Desenfocar suavemente el fondo en los planos de presentación. | Revisar cabello, manos, contorno de la ropa y legibilidad del texto. |

## Texto y marca

- **Dirección**. Cormorant Garamond para la línea principal y Poppins Medium para las líneas de apoyo. Blanco sobre la toma aérea sin placa negra. Conservar la entrada animada y la separación entre ubicación, calle y ciudad.
- **Diálogo**. Poppins SemiBold para énfasis, Medium y Light para conectores. Combinar bloques de distinto tamaño con entradas desde izquierda, derecha o abajo. Mantener el rostro libre y alternar texto detrás de la silueta y delante del torso.
- **Color**. Blanco para los conectores. Para el énfasis azul, degradado de `#91FFE2` por `#5ACFFF` a `#269AFF`. Para el verde, de `#00F59A` por `#0DFF7E` a `#F4FFDE`.
- **Cierre**. Fondo verde petróleo, logotipo blanco, retrato circular, nombre, afiliación, teléfono, correo y dirección. La tarjeta entra en 110,50 s y termina en fundido.

## Mezcla

La música instrumental original sube durante 1,55 s al inicio. Bajo el diálogo, la automatización baja normalmente al 31 % de amplitud, unos 10 dB por debajo del nivel musical de referencia. Recuperar gradualmente el nivel entre intervenciones. La voz se procesa con filtrado de graves, reducción de ruido GTCRN, ecualización y compresión según la toma.

La [hoja de efectos](EFECTOS.md) detalla la familia de sonidos aprobada en la apertura. Reservar los barridos graves para cambios de espacio. Usar clics y aire corto en palabras seleccionadas. El brillo acompaña la dirección y el cierre.

### Corte de cocina

1. Entre 40,42 y 40,53 s, pasar de la mezcla anterior a la instrumental limpia después de «dos baños».
2. Hacer coincidir el barrido largo a 40,59 s y el grave a 40,61 s con el cambio de plano a 40,60 s. Suprimir el barrido anterior de 42,50 s.
3. Acelerar al entrar y reducir la velocidad dentro de la cocina. El desenfoque radial ocupa diez fotogramas a cada lado del corte. Cambiar a la encimera a 43,50 s.
4. Recuperar la mezcla anterior entre 43,61 y 43,94 s. Conservar el corte de dormitorio a 46,50 s.

El SRT sirve como referencia de diálogo. Para cambiar palabras visibles en el MP4 hay que renderizar las capas correspondientes.
