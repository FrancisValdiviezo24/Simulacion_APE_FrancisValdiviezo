"""Consola, cuadros CSV y una figura con cuatro paneles por escenario."""
import csv
import math
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


def decision(chi, critico):
    return "Se rechaza H0" if chi > critico else "No se rechaza H0"


def guardar_tabla(ruta, encabezado, filas):
    with open(ruta, "w", newline="", encoding="utf-8") as archivo:
        escritor = csv.writer(archivo)
        escritor.writerow(encabezado)
        escritor.writerows(filas)


def mostrar(resultados, alfa, semilla, critico_u, critico_c):
    print(f"PYTHON | Monte Carlo | semilla={semilla} | alfa={alfa}")
    print("N         Pi estimado    Error          Segundos       Chi U(9 gl)   Chi circulo(1 gl)")
    for r in resultados:
        print(f"{r.cantidad:<9} {r.pi:.8f}     {r.error:.8f}     {r.segundos:.8f}     "
              f"{r.chi_uniformidad:.5f}       {r.chi_circulo:.5f}")
        print("          Uniformidad:", decision(r.chi_uniformidad, critico_u),
              "| Circulo:", decision(r.chi_circulo, critico_c))


def guardar(resultados, salida, critico_u, critico_c, semilla, multiplicador, modulo, alfa):
    salida = Path(salida)
    salida.mkdir(parents=True, exist_ok=True)
    filas = []
    frecuencias = []
    for r in resultados:
        filas.append([r.cantidad, r.dentro, r.pi, r.error, r.segundos,
                      r.chi_uniformidad, r.chi_circulo])
        for i, observado in enumerate(r.frecuencias):
            frecuencias.append([r.cantidad, i, i / 10, (i + 1) / 10, observado, r.cantidad / 10])
        graficar(r, salida, critico_u, critico_c)
    guardar_tabla(salida / "resumen.csv",
                  ["n", "dentro", "pi", "error", "segundos", "chi_uniformidad", "chi_circulo"], filas)
    guardar_tabla(salida / "frecuencias.csv",
                  ["n", "intervalo", "inferior", "superior", "observado", "esperado"], frecuencias)
    guardar_tabla(salida / "configuracion.csv", ["semilla", "multiplicador", "modulo", "intervalos", "alfa"],
                  [[semilla, multiplicador, modulo, 10, alfa]])
    print("Resultados y graficas PNG:", salida.resolve())


def graficar(r, salida, critico_u, critico_c):
    figura, ejes = plt.subplots(2, 2, figsize=(13, 9), layout="constrained")
    figura.suptitle(f"PYTHON - Monte Carlo para estimar π | N = {r.cantidad:,}", fontsize=17)
    colores = []
    for x, y in zip(r.puntos_x, r.puntos_y):
        colores.append("#147d92" if x*x + y*y <= 1 else "#d76b39")
    eje = ejes[0, 0]
    eje.scatter(r.puntos_x, r.puntos_y, c=colores, s=4, alpha=0.5)
    arco_x = [i / 200 for i in range(201)]
    eje.plot(arco_x, [math.sqrt(1-x*x) for x in arco_x], color="black", linewidth=1)
    eje.set(xlim=(0, 1), ylim=(0, 1), xlabel="X", ylabel="Y",
            title=f"Primeros {len(r.puntos_x)} puntos: azul dentro, naranja fuera", aspect="equal")
    eje = ejes[0, 1]
    eje.plot(r.pasos, r.estimaciones, color="#147d92", label="Estimación")
    eje.axhline(math.pi, color="#d43b42", label="π teórico")
    eje.set(xlabel="Puntos acumulados", ylabel="π estimado", title="Convergencia")
    eje.legend()
    eje = ejes[1, 0]
    eje.bar(range(10), r.frecuencias, color="#147d92", label="Observada")
    eje.axhline(r.cantidad / 10, color="#d43b42", label="Esperada")
    eje.set_xticks(range(10), [f"{i/10:.1f}" for i in range(10)])
    eje.set(xlabel="Límite inferior del intervalo de X", ylabel="Frecuencia", title="Uniformidad de X")
    eje.legend()
    eje = ejes[1, 1]
    eje.axis("off")
    filas = [["π estimado", f"{r.pi:.8f}"], ["Error absoluto", f"{r.error:.8f}"],
             ["Tiempo del ciclo (s)", f"{r.segundos:.6f}"], ["Dentro / total", f"{r.dentro} / {r.cantidad}"],
             ["Chi uniformidad (9 gl)", f"{r.chi_uniformidad:.5f}"],
             [f"Crítico {critico_u:.5f}", decision(r.chi_uniformidad, critico_u)],
             ["Chi círculo (1 gl)", f"{r.chi_circulo:.5f}"],
             [f"Crítico {critico_c:.5f}", decision(r.chi_circulo, critico_c)]]
    tabla = eje.table(cellText=filas, colLabels=["Estadístico", "Resultado"], loc="center", cellLoc="left")
    tabla.auto_set_font_size(False)
    tabla.set_fontsize(10)
    tabla.scale(1, 1.8)
    figura.savefig(salida / f"escenario_{r.cantidad}.png", dpi=150)
    plt.close(figura)
