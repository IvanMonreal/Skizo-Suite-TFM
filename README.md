# Estilización bidimensional automática de vídeo de acción real mediante modelos de difusión de vídeo: adaptadores de personaje, control estructural y consistencia temporal

- Author: Iván Monreal
- Supervisor: Nuria Torrado Robles
- Master's Degree: Artificial Intelligence
- University: Universidad Alfonso X el Sabio (UAX)
- Defense: December 2026
- Supervised Master's Theses Portfolio: [https://github.com/NTR-MathAI/Supervised-Master-Theses](https://github.com/NTR-MathAI/Supervised-Master-Theses)
- Keywords: Video Stylisation, Diffusion Models, Temporal Consistency, Low-Rank Adaptation (LoRA), Structural Conditioning, ComfyUI, Audiovisual Production.

## El proyecto

Este Trabajo Fin de Máster estudia cómo transformar rodaje de acción real en animación 2D con acabado pictórico. El caso de estudio es el cortometraje *Skizo*. Skizo_Suite reúne la preparación de planos, la generación de versiones y su revisión para montaje.

![Fotograma estilizado de un plano del cortometraje Skizo](fotograma-skizo.png)

![Diagrama del proceso de trabajo, desde la preparación hasta la entrega](proceso-suite.png)

## Alcance de la demostración

Este repositorio es una demostración académica de la interfaz de escritorio de Skizo_Suite. La demo descargable permite recorrer sus ocho pestañas y probar la revisión de vídeo. El recorrido muestra capturas y fotogramas de planos de *Skizo*. El visor interactivo utiliza dos clips sintéticos.

Por motivos de confidencialidad, los workflows de ComfyUI, los nodos propios, los modelos, los ajustes de generación y los archivos originales de rodaje se conservan en el entorno de la empresa. Forman parte de una investigación interna. Los archivos de este repositorio permiten ejecutar el visor, pero no generar planos estilizados ni reproducir el procedimiento completo del TFM.

## Ejecutar la demo de escritorio

Con Python 3 instalado, descarga el repositorio como ZIP, descomprímelo y ejecuta desde esa carpeta:

```powershell
python -m pip install PySide6
python suite_demo.py
```

En **Comprobar vídeo** puedes reproducir juntos los dos clips sintéticos, pausarlos y avanzar o retroceder un fotograma. `visor_qt.py` adapta el reproductor original y también admite dos vídeos locales con `python visor_qt.py original.mp4 version.mp4 --fps 24`. Indica la frecuencia real de los archivos.

## Las ocho pestañas

Las vistas utilizan capturas de Skizo_Suite y fotogramas de producción. Las pantallas de Vídeo · SCAIL, Combinar fondo y luz y Comprobar referencias se ilustran con fotogramas extraídos de esas capturas. Los códigos de plano, los prompts y los ajustes internos se han cubierto en las capturas originales que los mostraban.

<details>
<summary>Vídeo · SCAIL</summary>

![Pestaña de vídeo con las entradas del plano y la imagen inicial](suite-01-video-scail.png)
</details>

<details>
<summary>Imágenes · Qwen 2.1</summary>

![Pestaña de selección de fotogramas y referencias visuales](suite-02-imagenes.png)
</details>

<details open>
<summary>Vídeo largo · H3</summary>

![Panel de preparación y revisión de un plano largo](suite-03-video-largo.png)
</details>

<details>
<summary>Cambio · H3</summary>

![Pestaña de preparación del cambio de personaje](suite-04-cambio.png)
</details>

<details>
<summary>Cambio Luz</summary>

![Pestaña Cambio Luz de Skizo_Suite](suite-05-cambio-luz.png)
</details>

<details>
<summary>Combinar fondo y luz</summary>

![Pestaña de composición de fondo e iluminación](suite-06-fondo-y-luz.png)
</details>

<details>
<summary>Comprobar referencias</summary>

![Galería de referencias por secuencia](suite-07-referencias.png)
</details>

<details open>
<summary>Comprobar vídeo</summary>

![Pestaña de revisión que agrupa el original y las versiones de cada plano](suite-08-comprobar-video.png)
</details>

## Evaluación

El estudio compara tres versiones del cortometraje y examina aspectos como la duración de los planos, la continuidad temporal, la identidad visual y el ajuste al doblaje. También incorpora una comparación ciega. Las métricas describen diferencias entre versiones y la elección de las finales corresponde al equipo de producción.

## Contribución y alcance

El proceso se diseñó y ajustó a partir de pruebas y revisiones con el equipo de producción. Claude Code asistió en la programación de la Suite.
