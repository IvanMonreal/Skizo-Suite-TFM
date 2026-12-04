"""Recalcula los resultados que tienen observaciones disponibles en el paquete."""

import csv
import json
import math
from itertools import combinations, product
from pathlib import Path
from statistics import median


DATOS = Path(__file__).with_name("datos")


def rangos(valores):
    """Asigna el rango medio a las observaciones empatadas."""
    resultado = [0.0] * len(valores)
    orden = sorted(range(len(valores)), key=valores.__getitem__)
    inicio = 0
    while inicio < len(orden):
        fin = inicio + 1
        while fin < len(orden) and valores[orden[fin]] == valores[orden[inicio]]:
            fin += 1
        for posicion in orden[inicio:fin]:
            resultado[posicion] = (inicio + 1 + fin) / 2
        inicio = fin
    return resultado


def friedman_tres_versiones(filas):
    sumas = [sum(columna) for columna in zip(*(rangos(fila) for fila in filas))]
    n = len(filas)
    empates = sum(
        fila.count(valor) ** 3 - fila.count(valor)
        for fila in filas for valor in set(fila)
    )
    correccion = 1 - empates / (24 * n)
    if not correccion:
        raise ValueError("Friedman no se define si los tres grupos empatan en todas las filas.")
    estadistico = (sum(rango ** 2 for rango in sumas) / n - 12 * n) / correccion
    # Para dos grados de libertad, la cola de la distribución chi-cuadrado es exp(-x/2).
    return {"chi2": estadistico, "p": math.exp(-estadistico / 2)}


def wilcoxon_exacto(diferencias):
    """Contraste bilateral por permutación de signos, descartando diferencias cero."""
    no_nulas = [d for d in diferencias if d]
    r = rangos(list(map(abs, no_nulas)))
    observado = abs(sum(math.copysign(rango, d) for d, rango in zip(no_nulas, r)))
    extremos = sum(
        abs(sum(signo * rango for signo, rango in zip(signos, r))) >= observado
        for signos in product((-1, 1), repeat=len(r))
    )
    return extremos / 2 ** len(r)


def ajuste_holm(valores_p):
    ajustados = {}
    maximo_previo = 0.0
    for i, nombre in enumerate(sorted(valores_p, key=valores_p.__getitem__)):
        maximo_previo = max(maximo_previo, (len(valores_p) - i) * valores_p[nombre])
        ajustados[nombre] = min(1.0, maximo_previo)
    return ajustados


def main():
    with (DATOS / "pi1_duracion_9_planos.csv").open(newline="", encoding="utf-8") as f:
        versiones = ("v1", "v2", "v3")
        filas = [tuple(int(fila[v]) for v in versiones) for fila in csv.DictReader(f)]
    with (DATOS / "pi2_uniones_por_video.csv").open(newline="", encoding="utf-8") as f:
        por_video = list(csv.DictReader(f))
    resumen = json.loads((DATOS / "resumenes_exportados.json").read_text(encoding="utf-8"))
    comparaciones = {}
    for anterior, posterior in combinations(range(len(versiones)), 2):
        diferencias = [fila[posterior] - fila[anterior] for fila in filas]
        comparaciones[f"{versiones[posterior]}_frente_a_{versiones[anterior]}"] = {
            "mejora": sum(d < 0 for d in diferencias),
            "empata": sum(d == 0 for d in diferencias),
            "empeora": sum(d > 0 for d in diferencias),
            "p_wilcoxon": wilcoxon_exacto(diferencias),
        }
    holm = ajuste_holm({k: v["p_wilcoxon"] for k, v in comparaciones.items()})
    for nombre, datos in comparaciones.items():
        datos["p_holm"] = holm[nombre]

    pi2 = resumen["pi2_resumen"]["finales de v3"]
    uniones = sum(int(fila["uniones"]) for fila in por_video)
    sobre_umbral = sum(int(fila["por_encima_p95_control"]) for fila in por_video)
    if (len(por_video), uniones, sobre_umbral) != (
        pi2["videos"], pi2["uniones"], pi2["por_encima_p95_control"]
    ):
        raise ValueError("Las sumas por vídeo no coinciden con el resumen exportado de PI2.")
    coste = resumen["pi5_coste"]
    total_horas = (coste["total_min_medido"] + coste["total_min_estimado_resto"]) / 60
    resultado = {
        "recalculado": {
            "PI1_M1": {
                "n_planos": len(filas),
                "medianas_fotogramas": dict(zip(versiones, map(median, zip(*filas)))),
                "friedman": friedman_tres_versiones(filas),
                "pares": comparaciones,
            },
            "PI2_sumas_por_video": {
                "n_videos": len(por_video), "n_uniones": uniones,
                "n_sobre_umbral_numerico": sobre_umbral,
            },
            "PI5_total_horas_a_partir_de_subtotales": total_horas,
        },
        "lectura_de_resumenes_exportados": {
            "PI2_uniones_alineadas_con_rodaje": pi2["rodaje"]["n"],
            "PI2_cociente_mediano_union_rodaje": pi2["cociente_union_rodaje"],
            "PI2_intervalo_cociente": pi2["ic_cociente_por_videos"],
            "PI3_pares": {k: v["n"] for k, v in resumen["pi3_pares_pase_de_cara"].items()},
            "PI4_M5_AUC": resumen["pi4_metricas_dentro_del_plano"]["m5_movimiento"]["auc_medio"],
            "PI5_mediana_minutos_por_version": coste["min_por_version_medido"]["mediana"],
        },
    }
    print(json.dumps(resultado, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
