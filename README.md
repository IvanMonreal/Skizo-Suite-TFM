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

![Diagrama del proceso de trabajo, desde la preparación hasta la entrega](proceso-suite.png)

## Demo del visor

Descarga esta carpeta y abre `index.html` en el navegador. Elige un plano y una versión. Puedes reproducir la comparación, avanzar un fotograma a la vez y marcar una versión como final durante la sesión. Las escenas son animaciones sintéticas creadas para la demo y representan únicamente las funciones de revisión.

`visor_qt.py` contiene una adaptación independiente del reproductor PySide6 de la Suite original. Para probarlo con dos vídeos locales, instala PySide6 y ejecuta:

```powershell
python -m pip install PySide6
python visor_qt.py original.mp4 version.mp4 --fps 24
```

La demo web funciona sin dependencias, sin conexión y sin material del corto. La demostración del visor es independiente del sistema de generación. Los workflows de ComfyUI, los modelos, los nodos, los parámetros y el material audiovisual de producción se conservan en el entorno de la empresa.

## Evaluación

El estudio compara tres versiones del cortometraje y examina aspectos como la duración de los planos, la continuidad temporal, la identidad visual y el ajuste al doblaje. También incorpora una comparación ciega. Las métricas describen diferencias entre versiones y la elección de las finales corresponde al equipo de producción.

## Contribución y alcance

El proceso se diseñó y ajustó a partir de pruebas y revisiones con el equipo de producción. Claude Code asistió en la programación de la Suite.
