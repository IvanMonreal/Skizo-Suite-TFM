# Material complementario de la evaluación de Skizo_Suite

Este paquete acompaña a los apartados 4.3 y 4.5, al capítulo 5 y a los anexos A, B y D del TFM de Iván Monreal. Reúne datos de la evaluación recuperados del recopilatorio y código de recálculo. La implementación completa y los flujos de producción se conservan en el entorno de la empresa por acuerdo de confidencialidad.

## Qué planos se comparan

El montaje cambió a lo largo de la producción. La comparación principal incluye los 39 planos para los que se conservaron salidas de v1, v2 y v3 correspondientes al mismo tramo de rodaje. Los vídeos se emparejaron por contenido. El número de planos varía por métrica según sus requisitos y los archivos disponibles. Por ejemplo, para medir el error de duración antes del encaje se conservaron salidas comparables en las tres versiones de nueve planos.

La Figura 6 del TFM muestra cuatro planos para ilustrar visualmente la evolución. Cada fila compara el mismo instante del rodaje en las tres versiones. El tamaño de la muestra de cada análisis se indica por separado.

## Resultados del estudio

| Pregunta | Material | Qué se puede comprobar |
|---|---|---|
| PI1 · Versiones | Nueve filas de duración y resúmenes por métrica | Medianas de M1, Friedman y los tres contrastes pareados de Wilcoxon con Holm para los nueve planos antes del encaje. El resto de los contrastes se conserva como resumen. |
| PI2 · Uniones | Diez filas por vídeo y resúmenes de v3 | El número de vídeos y uniones y el recuento por encima del percentil 95 del control. El cociente frente al rodaje y su intervalo se conservan como resultados exportados. |
| PI3 · Pase de cara | Resúmenes pareados de M6 y M8 | Se conserva el tamaño de muestra, el sentido de los cambios y el contraste exportado de cada métrica. |
| PI4 · Selección | Resúmenes por métrica y de la combinación | AUC, aciertos y contrastes exportados. Volver a ajustar la combinación requiere los datos por candidato. |
| PI5 · Coste | Resumen del tiempo medido y subtotales | Total de horas a partir de los minutos registrados y estimados. Se mantiene la distinción entre ambos subtotales. |

### Qué muestran los resultados

- **Duración.** En los nueve planos comparables antes del encaje, el error mediano fue de 2, 1 y 0 fotogramas en v1, v2 y v3, respectivamente. Frente a v2, v3 mejoró en siete planos y empató en dos. El contraste pareado de Wilcoxon con Holm dio *p* = 0,047.
- **Uniones.** Se contabilizaron 21 uniones de 10 vídeos finales de v3. En las 20 alineadas con el rodaje, el cociente mediano de cambio de imagen frente a ese mismo instante del rodaje fue de 1,23. El cociente se conserva como dato exportado. La revisión a velocidad normal permite valorar la perceptibilidad del cambio.
- **Selección.** La métrica de movimiento obtuvo un AUC medio de 0,63 al comparar la final con alternativas del mismo plano. Tras el ajuste de Holm, ninguna métrica distinguió las finales de forma concluyente.
- **Coste.** Los subtotales suman 26,2 horas de cálculo.

Las comparaciones describen la evolución dentro de la producción de *Skizo*. Entre versiones cambiaron varios elementos del proceso a la vez, de modo que estas diferencias no aíslan el efecto de un modelo o de un ajuste.

### Ejecutar el recálculo

Desde esta carpeta, con Python 3.12 o posterior, sin paquetes adicionales:

```text
python recalcular.py
```

La sección `recalculado` contiene resultados obtenidos de las filas o de los subtotales distribuidos. La sección `lectura_de_resumenes_exportados` reproduce cifras agregadas de origen. Los identificadores `P01` y `U01` se asignan por tabla para omitir el código de producción de cada plano.

En PI2, `por_encima_p95_control` procede del campo `visibles` de la exportación. Cuenta uniones que superan un umbral de cambio entre fotogramas. La perceptibilidad se valora al revisar las imágenes en movimiento.

### Cálculo de la métrica de uniones a partir de errores

```text
python m4_desde_errores.py --ejemplo
python m4_desde_errores.py --entrada ruta/al/archivo.json
```

El JSON de entrada contiene `errores` (lista de errores de deformación tras compensar el movimiento, en orden temporal y con `null` si falta un error), `inicio` (índice del primer fotograma de mezcla, desde cero) y `solape` (anchura en fotogramas). La entrada de la posición `t` corresponde a la transición del fotograma `t` al `t+1`. El script calcula el máximo en la unión dividido por la mediana de los vecinos, según el cálculo identificado en el script histórico de v1/v2. El ejemplo incorpora errores sintéticos y devuelve 3,0. La lectura del vídeo, la alineación con el rodaje y la estimación de flujo óptico requieren los medidores y las fuentes de producción.

## Procedencia, entorno y alcance

- **Fuentes de los datos.** La duración de los nueve planos se extrae de `pi1_por_plano.xlsx`, grupo `v1_v2_v3`, medida `m1_directa`. Los datos por vídeo de PI2 y los resúmenes proceden de `resultados.json`. Algunas hojas del recopilatorio contienen conversiones automáticas de decimales a enteros o fechas. Se utilizaron las columnas de duración que se pudieron contrastar con el JSON y las tablas agregadas del JSON.
- **Evaluación original.** Los informes técnicos documentan `onnxruntime-gpu 1.23.2` para el análisis facial y `matplotlib 3.11.2` para las figuras. El anexo D documenta Python 3.13 para la Suite, junto con PySide6, ComfyUI, FFmpeg y una NVIDIA H100 para la generación. El recálculo se comprobó con Python 3.12.
- **Semillas.** El manifiesto de generaciones de v3 conserva semillas en parte de sus registros. Corresponden a la generación de producción. Las semillas exactas del remuestreo original no están documentadas en los materiales revisados. Los recálculos y el ejemplo de M4 son deterministas.
- **Archivos originales.** Se localizó el script histórico de uniones de v1/v2, que depende de módulos internos y de archivos de trabajo. Para repetir la medición completa hacen falta los scripts `medidor` y `analisis`, las tablas de observaciones originales y el acceso autorizado a los vídeos, el rodaje y las láminas de referencia.


## Workflow de generación

[Workflow de Cambio H3 con referencias de ejemplo](workflow/README.md). El grafo procede de Skizo_Suite e incluye un vídeo y una imagen sintéticos para probar la generación con los pesos públicos de H3.
