"""Calcula M4 a partir de errores entre fotogramas ya compensados por movimiento."""

import argparse
import json
import math
from pathlib import Path
from statistics import median


def salto_relativo(errores, inicio, solape):
    """Compara el error máximo de la unión con la mediana de sus vecinos."""
    if inicio < 1 or solape < 0:
        raise ValueError("El inicio debe ser positivo y el solape no puede ser negativo.")
    desde, hasta = inicio - 1, inicio + solape + 1
    zona = errores[desde:hasta]
    vecinos = errores[max(0, desde - 10):desde] + errores[hasta:hasta + 10]
    if len(zona) != hasta - desde or any(valor is None for valor in zona):
        raise ValueError("Faltan transiciones dentro de la zona de unión.")
    vecinos = [valor for valor in vecinos if valor is not None]
    if len(vecinos) < 6:
        raise ValueError("Hacen falta al menos seis transiciones vecinas válidas.")
    if any(not math.isfinite(valor) or valor < 0 for valor in zona + vecinos):
        raise ValueError("Los errores utilizados deben ser finitos y no negativos.")
    maximo_zona = max(zona)
    mediana_vecinos = median(vecinos)
    return {
        "m4": maximo_zona / max(mediana_vecinos, 1e-6),
        "error_maximo_zona": maximo_zona,
        "error_mediano_vecinos": mediana_vecinos,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    entradas = parser.add_mutually_exclusive_group(required=True)
    entradas.add_argument("--ejemplo", action="store_true", help="Usa una secuencia sintética.")
    entradas.add_argument("--entrada", type=Path, help="Lee un JSON con errores, inicio y solape.")
    args = parser.parse_args()
    if args.ejemplo:
        errores = [0.02] * 30
        errores[12] = 0.06
        datos = {"errores": errores, "inicio": 12, "solape": 3}
    else:
        datos = json.loads(args.entrada.read_text(encoding="utf-8"))
    print(json.dumps({"ejemplo_sintetico": args.ejemplo, **salto_relativo(**datos)}, indent=2))


if __name__ == "__main__":
    main()
