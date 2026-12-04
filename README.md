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

## Visor de escritorio

`visor_qt.py` adapta el reproductor PySide6 de Skizo_Suite para comparar dos vídeos en una ventana de escritorio. Descarga el repositorio y ejecuta desde la carpeta descomprimida:

```powershell
python -m pip install PySide6
python visor_qt.py
```

Al abrirse, el visor carga dos clips sintéticos para probar la reproducción, la pausa y el avance por fotogramas. Para comparar tus propios vídeos locales, ejecuta `python visor_qt.py original.mp4 version.mp4 --fps 24` e indica los fotogramas por segundo de los archivos.

Esta versión de escritorio muestra el componente de revisión. Los workflows de ComfyUI, los modelos, los nodos propios, los ajustes de generación y el material audiovisual de la producción se conservan en el entorno de la empresa.

## Evaluación

El estudio compara tres versiones del cortometraje y examina aspectos como la duración de los planos, la continuidad temporal, la identidad visual y el ajuste al doblaje. También incorpora una comparación ciega. Las métricas describen diferencias entre versiones y la elección de las finales corresponde al equipo de producción.

## Contribución y alcance

El proceso se diseñó y ajustó a partir de pruebas y revisiones con el equipo de producción. Claude Code asistió en la programación de la Suite.
