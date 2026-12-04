# Cambio H3 con referencias de ejemplo

Este JSON en formato API procede del workflow `SKIZO_H3_Cambio.json` utilizado en la pestaña **Cambio · H3** de Skizo_Suite. Conserva sus 19 nodos, sus conexiones y los ajustes de resolución, duración, muestreo y exportación. La imagen y el vídeo de rodaje se han sustituido por referencias sintéticas y se ha incluido un prompt de sustitución de personaje para el ejemplo.

Los dos LoRAs de producción están desactivadas con fuerza cero. Sus nodos apuntan al archivo del LoRA Turbo pública para que el grafo se pueda validar con los modelos listados aquí. El LoRA Turbo activo conserva su ajuste original. Si no se activa el LoRa turbo, hay que ajustar el número de "steps" a 20. El vídeo de entrada contiene 141 fotogramas a 24 fps y una pista silenciosa. La imagen muestra al robot que sirve de referencia para sustituir al personaje.

## Requisitos

- ComfyUI con soporte nativo de **MiniMax H3 Reference to Video**. [Documentación de ComfyUI](https://github.com/Comfy-Org/docs/blob/main/tutorials/video/minimax/minimax-h3-native.mdx)
- **VideoHelperSuite** para cargar el plano, consultar sus fotogramas y exportar el vídeo. [Repositorio de VideoHelperSuite](https://github.com/Kosinkadink/ComfyUI-VideoHelperSuite)
- Los siguientes pesos oficiales en las carpetas correspondientes de ComfyUI. [Pesos de MiniMax H3](https://huggingface.co/Comfy-Org/MiniMax-H3)

| Carpeta | Archivo |
|---|---|
| `models/diffusion_models` | `minimax_h3_ref2va_pruned_int8_convrot.safetensors` |
| `models/text_encoders` | `qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors` |
| `models/vae` | `minimax_h3_video_vae_fp16.safetensors` |
| `models/vae` | `minimax_h3_audio_vae_fp32.safetensors` |
| `models/loras` | `minimax_h3_ref2v_turbo_4step_v0.1_comfyui_bf16.safetensors` |

## Ejecutar

Inicia ComfyUI en un equipo compatible con los modelos y abre una terminal en esta carpeta. El script copia las dos referencias a `ComfyUI/input` y envía el grafo al servidor local en el puerto 8188.

```text
python ejecutar_cambio_h3.py --directorio-comfyui "/ruta/a/ComfyUI"
```

También se puede enviar el JSON directamente al endpoint `/prompt` de ComfyUI dentro de la propiedad `prompt`, tras colocar las referencias en `input`. El nodo de vídeo guarda la generación bajo el prefijo `h3_cambio` en la carpeta de salida.

Se cotejaron los nodos y las conexiones con el workflow original y se verificó la lectura de las referencias. La generación completa requiere los pesos de H3 y un entorno compatible con su inferencia.
