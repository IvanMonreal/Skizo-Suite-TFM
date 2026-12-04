"""Envía el workflow de Cambio H3 a una instalación local de ComfyUI."""

import argparse
import json
import shutil
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen


CARPETA = Path(__file__).resolve().parent
GRAFO = CARPETA / "SKIZO_H3_Cambio_ejemplo_api.json"
ENTRADAS = ("demo_h3_rodaje.mp4", "demo_h3_referencia.png")
SERVIDOR = "http://127.0.0.1:8188"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--directorio-comfyui", type=Path, required=True, help="Carpeta raíz de ComfyUI.")
    args = parser.parse_args()
    carpeta_entrada = args.directorio_comfyui / "input"
    if not carpeta_entrada.is_dir():
        raise SystemExit(f"No se encontró la carpeta de entrada de ComfyUI: {carpeta_entrada}")
    for entrada in ENTRADAS:
        origen, destino = CARPETA / entrada, carpeta_entrada / entrada
        if not destino.exists():
            shutil.copyfile(origen, destino)
        elif destino.read_bytes() != origen.read_bytes():
            raise SystemExit(f"Ya existe un archivo distinto con ese nombre: {destino}")

    prompt = {"prompt": json.loads(GRAFO.read_text(encoding="utf-8"))}
    peticion = Request(
        f"{SERVIDOR}/prompt",
        data=json.dumps(prompt).encode("utf-8"),
        headers={"Content-Type": "application/json"},
    )
    try:
        with urlopen(peticion, timeout=30) as respuesta:
            trabajo = json.load(respuesta)
    except HTTPError as error:
        detalle = error.read().decode("utf-8", errors="replace")
        raise SystemExit(f"ComfyUI rechazó el workflow ({error.code}): {detalle}") from error
    except URLError as error:
        raise SystemExit(f"No se pudo conectar con ComfyUI en {SERVIDOR}: {error.reason}") from error
    print(f"Workflow en cola. Identificador: {trabajo['prompt_id']}")


if __name__ == "__main__":
    main()
