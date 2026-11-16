"""Ejecutar despues de Java y Python. Compara archivos, no repite simulaciones."""
import csv
import math
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from vista import guardar_tabla


def leer(ruta):
    with open(ruta, encoding="utf-8") as archivo:
        return list(csv.DictReader(archivo))


def comparar(raiz, carpeta_salida, tolerancia):
    java = leer(raiz / "java/resultados/resumen.csv")
    python = leer(raiz / "python/resultados/resumen.csv")
    if leer(raiz / "java/resultados/configuracion.csv") != leer(raiz / "python/resultados/configuracion.csv"):
        raise ValueError("Las configuraciones de Java y Python son diferentes.")
    if [r["n"] for r in java] != [r["n"] for r in python]:
        raise ValueError("Los tamanos de muestra no coinciden.")
    frecuencias_j = leer(raiz / "java/resultados/frecuencias.csv")
    frecuencias_p = leer(raiz / "python/resultados/frecuencias.csv")
    if frecuencias_j != frecuencias_p:
        raise ValueError("Las frecuencias de ambos lenguajes son diferentes.")
    carpeta_salida.mkdir(parents=True, exist_ok=True)
    filas = []
    for j, p in zip(java, python):
        for campo in ["dentro", "pi", "error", "chi_uniformidad", "chi_circulo"]:
            if not math.isclose(float(j[campo]), float(p[campo]), rel_tol=0, abs_tol=tolerancia):
                raise ValueError(f"Diferencia en N={j['n']}, campo={campo}")
        tiempo_j, tiempo_p = float(j["segundos"]), float(p["segundos"])
        filas.append([j["n"], j["pi"], p["pi"], j["error"], p["error"], tiempo_j, tiempo_p,
                      j["chi_uniformidad"], p["chi_uniformidad"], j["chi_circulo"], p["chi_circulo"]])
        figura, ejes = plt.subplots(2, 2, figsize=(12, 8), layout="constrained")
        figura.suptitle(f"Comparativa Java / Python | N = {int(j['n']):,}")
        campos = ["pi", "error", "segundos"]
        titulos = ["Estimación de π", "Error absoluto", "Tiempo del ciclo (segundos)"]
        for eje, campo, titulo in zip(ejes.flat, campos, titulos):
            eje.bar(["Java", "Python"], [float(j[campo]), float(p[campo])], color=["#147d92", "#d76b39"])
            eje.set_title(titulo)
            if campo == "pi":
                eje.axhline(math.pi, color="black", linestyle="--", label="π teórico")
                eje.legend()
        eje = ejes[1, 1]
        eje.axis("off")
        tabla = eje.table(cellText=[
            ["Uniformidad (9 gl)", f"{float(j['chi_uniformidad']):.5f}", f"{float(p['chi_uniformidad']):.5f}"],
            ["Círculo (1 gl)", f"{float(j['chi_circulo']):.5f}", f"{float(p['chi_circulo']):.5f}"]],
            colLabels=["Chi cuadrado", "Java", "Python"], loc="center")
        tabla.auto_set_font_size(False)
        tabla.set_fontsize(10)
        tabla.scale(1, 2)
        figura.savefig(carpeta_salida / f"comparacion_{j['n']}.png", dpi=150)
        plt.close(figura)
    guardar_tabla(carpeta_salida / "comparacion.csv",
                  ["n", "pi_java", "pi_python", "error_java", "error_python", "segundos_java",
                   "segundos_python", "chi_uniformidad_java", "chi_uniformidad_python",
                   "chi_circulo_java", "chi_circulo_python"], filas)
    mejor = min(java, key=lambda r: float(r["error"]))
    texto = (f"Resultados numericos coincidentes en los {len(java)} escenarios.\n"
             f"Mejor aproximacion de esta ejecucion: N={mejor['n']}, pi={mejor['pi']}, error={mejor['error']}.\n"
             "Tiempos de una ejecucion; no representan un benchmark concluyente.\n")
    for j, p in zip(java, python):
        ganador = "Java" if float(j["segundos"]) < float(p["segundos"]) else "Python"
        texto += f"N={j['n']}: menor tiempo observado en {ganador}.\n"
    (carpeta_salida / "conclusiones.txt").write_text(texto, encoding="utf-8")
    print(texto)


if __name__ == "__main__":
    # Configuracion de la herramienta de comparacion.
    raiz = Path(__file__).resolve().parent.parent
    carpeta_salida = raiz / "comparativa"
    tolerancia = 1e-12
    comparar(raiz, carpeta_salida, tolerancia)
