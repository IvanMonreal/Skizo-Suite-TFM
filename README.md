# Estilización bidimensional automática de vídeo de acción real mediante modelos de difusión de vídeo: adaptadores de personaje, control estructural y consistencia temporal

- Author: Iván Monreal
- Supervisor: Nuria Torrado Robles
- Master's Degree: Artificial Intelligence
- University: Universidad Alfonso X el Sabio (UAX)
- Defense: December 2026
- Supervised Master's Theses Portfolio: [https://github.com/NTR-MathAI/Supervised-Master-Theses](https://github.com/NTR-MathAI/Supervised-Master-Theses)
- Keywords: Video Stylisation, Diffusion Models, Temporal Consistency, Low-Rank Adaptation (LoRA), Structural Conditioning, ComfyUI, Audiovisual Production.

## Preparación para su publicación

**Copia de trabajo pendiente de revisión:** este material procede de un archivo de preparación para publicación. Antes de subirlo deben comprobarse los derechos sobre el código, los nodos y workflows, los datos de producción, las rutas y las condiciones de uso de cada dependencia. La licencia del código propio está pendiente de decisión. No se incluyen los modelos ni el material audiovisual del corto.

El proyecto se desarrolló mediante un proceso iterativo de diseño, pruebas y revisión humana; se utilizó Claude como asistente de programación. Además, una función de la Suite puede emplear Claude para preparar un borrador de prompt, como describe el código.

## Instalación inicial (Windows)

Con Python 3.13 instalado, abre una terminal en la carpeta del proyecto y ejecuta:

```powershell
py -3.13 -m venv .venv
.\.venv\Scripts\python.exe -m pip install --upgrade pip
.\.venv\Scripts\python.exe -m pip install PySide6 numpy opencv-python Pillow requests
.\.venv\Scripts\python.exe comprobar.py
.\.venv\Scripts\python.exe app.py
```

Esta instalación cubre las dependencias básicas identificadas en el material recibido; algunas funciones necesitan paquetes adicionales, FFmpeg, ComfyUI, nodos y modelos compatibles. `comprobar.py` ayuda a identificar elementos que falten. El flujo completo no se ha verificado en un entorno limpio y los marcadores de configuración requieren valores apropiados antes del uso.

## Skizo_Suite

Código de la aplicación **Skizo_Suite** y de los nodos propios de ComfyUI desarrollados para el Trabajo Fin de
Máster *Estilización bidimensional automática de vídeo de acción real mediante modelos de difusión de vídeo*
(Máster Universitario en Inteligencia Artificial, Universidad Alfonso X el Sabio, 2026).

Skizo_Suite es una aplicación de escritorio (Python + PySide6) que organiza la conversión de planos rodados con
actores en animación 2D pintada para el cortometraje *Skizo*. No genera nada por sí misma: prepara las entradas de
cada plano (vídeo del rodaje, imágenes de referencia, personajes, prompts), lanza el workflow que toca en un
servidor de ComfyUI, recoge el resultado, lo encaja al número de fotogramas del montaje y lo guarda como una
versión numerada del plano, con un fichero `.json` al lado con todos los ajustes usados.

Es una copia preparada a partir del repositorio de trabajo que requiere revisión antes de publicarse: las rutas de red, las direcciones de los servidores, los
nombres de las personas del equipo y los nombres de fichero de los modelos propios se han sustituido por
marcadores entre `< >` (por ejemplo `<SERVIDOR>`, `<RUTA_COMPARTIDA>`, `<LORA_H3_JAKE>`). Para usarla hay que
darles un valor en `skizo/config.py` (o con las variables de entorno que ese fichero lee).

## Estructura

```
app.py                  la ventana (punto de entrada)
comprobar.py            comprueba antes de trabajar: material, ffmpeg, workflow, ComfyUI, nodos y LoRAs
generar.py              generar un plano desde la línea de comandos
guardar_video.py        guardar en su plano un vídeo hecho a mano en ComfyUI
skizo/                  la lógica: proyecto y planos, llamadas a ComfyUI, encaje de fotogramas, versiones,
                        pase de cara, prompts largos, luz, montaje de referencias...
ventana/                las pestañas y diálogos de la interfaz (PySide6)
montaje/                lectura del montaje para sacar el vídeo de referencia de cada plano
remoto/                 scripts que se ejecutan en el servidor de la GPU
comparativa/            página para comparar los resultados de varios modelos en los mismos planos
workflows/              los workflows de ComfyUI (formato API) que lanza cada pestaña
nodos_comfyui/          los nodos propios de ComfyUI (cada uno con su __init__.py y sus pruebas)
tests/                  pruebas automáticas (con un ComfyUI falso: no necesitan GPU)
```

## Requisitos

- Windows 10/11 y Python 3 (se ha usado con Python 3.13), con `PySide6`, `numpy`, `opencv-python`, `Pillow` y `requests`.
  Algunas funciones usan además `torch`, `transformers`, `onnxruntime` y `safetensors`.
- `ffmpeg` y `ffprobe` en el `PATH`.
- Un servidor de **ComfyUI** con GPU (en el proyecto se usó una NVIDIA H100) con los nodos de `nodos_comfyui/`
  instalados y los modelos que piden los workflows: Wan 2.1 SCAIL-2, Qwen-Image 2.1, MiniMax H3 y NKD Relight.
- La estructura de carpetas del proyecto (secuencias y planos) que describe `skizo/proyecto.py`.

## Cómo se lanza

```
python comprobar.py      # antes de nada: dice qué falta y qué hacer
python app.py            # la ventana
python tests\test_planos.py          # las pruebas se lanzan una a una (test_*.py en tests\ y en cada nodo)
```

## Las pestañas

| Pestaña | Qué hace | Workflow |
|---|---|---|
| Vídeo · SCAIL | Vídeo de referencia del plano y generación con Wan 2.1 SCAIL-2 | `SKIZO_Wan_SCAIL2.json` |
| Imágenes · Qwen 2.1 | La imagen inicial del plano con el personaje pintado (Qwen-Image 2.1) | `SKIZO_Qwen21_Imagen.json` |
| Vídeo largo · H3 | Planos largos con MiniMax H3 por ventanas: rodaje, imágenes, personajes, prompt por tramos y generación | `SKIZO_H3_Largo_Escena.json` |
| Cambio · H3 | El personaje sustituye al actor del vídeo, con su acción y su boca | `SKIZO_H3_Cambio.json` |
| Pase de cara (opcional, en las dos de H3) | Repinta la cara del personaje en el vídeo ya generado | `SKIZO_H3_Cara_Larga.json` |
| Luz · NKD | Luz de la imagen con NKD Relight, elegida en un editor con vista en directo | `SKIZO_Luz_NKD.json` |
| Combinar fondo y luz | Une el personaje con el fondo y ajusta la luz | `SKIZO_Combinar_Fondo_Luz.json` |
| Comprobar vídeo | Todas las versiones de cada plano al lado del rodaje; ahí se marca la final | — |

## Qué NO incluye

- **Modelos ni pesos**: ni los modelos públicos (se descargan de sus fuentes oficiales) ni los **LoRAs de
  personaje y de estilo** entrenados para el corto.
- **Material del cortometraje**: ni vídeos, ni imágenes, ni audio, ni el montaje, ni la hoja de producción. Por eso
  algunas pruebas que leían ese material no están en esta copia.
- Datos de acceso a servicios (servidores, hojas de cálculo en la nube): los valores están sustituidos.
- Algunos componentes externos no se incluyen completos y deben instalarse desde sus proyectos originales. Hay archivos de terceros en esta copia, entre ellos código identificado con licencia Apache 2.0 y una copia de `timeline.py` identificada como GPL-3.0. Es necesario revisar sus avisos y obligaciones antes de distribuir el conjunto. `nodos_comfyui/comfyui_h3_long_preview` contiene un parche sobre un nodo de terceros.

## Licencia

Pendiente de decidir por el autor.
