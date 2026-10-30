import csv
import math

from modelo.generador_lcg import GeneradorLCG
from vista.vista_terminal import VistaTerminal

class ControladorLCG:
    """Lógica de la práctica: generar, analizar, guardar y graficar."""

    def __init__(self, a, c, m, semilla, otra_semilla, cantidad, carpeta_resultados):
        self.a = a
        self.c = c
        self.m = m
        self.semilla = semilla
        self.otra_semilla = otra_semilla
        self.cantidad = cantidad
        self.resultados = carpeta_resultados
        self.vista = VistaTerminal()

    def generar(self, gen, cantidad):
        """Devuelve una lista de (n, X(n), U(n))."""
        datos = []
        for n in range(1, cantidad + 1):
            x = gen.siguiente()
            datos.append((n, x, x / gen.m))
        return datos

    def calcular_periodo(self, gen, limite):
        """Genera hasta 'limite' números y busca cuándo se repite un valor."""
        vistos = {gen.x: 0}
        for n in range(1, limite + 1):
            x = gen.siguiente()
            if x in vistos:
                return n - vistos[x]
            vistos[x] = n
        return None  # no se repitió dentro del límite

    def cumple_hull_dobell(self, a, c, m):
        """Condiciones para tener período completo (= m) cuando m es potencia de 2."""
        return math.gcd(c, m) == 1 and (a - 1) % 2 == 0 and (a - 1) % 4 == 0

    def guardar_csv(self, datos, ruta):
        self.resultados.mkdir(exist_ok=True)
        with open(ruta, "w", newline="") as archivo:
            escritor = csv.writer(archivo)
            escritor.writerow(["n", "X", "U"])
            for n, x, u in datos:
                escritor.writerow([n, x, f"{u:.10f}"])

    def graficar(self, datos, ruta):
        try:
            import matplotlib
            matplotlib.use("Agg")
            import matplotlib.pyplot as plt
        except ImportError:
            self.vista.mensaje("matplotlib no está instalado: no se generó la gráfica")
            return
        u = [fila[2] for fila in datos]
        fig, (g1, g2) = plt.subplots(1, 2, figsize=(12, 5))
        g1.plot(range(1, 201), u[:200], marker=".", linewidth=0.8)
        g1.set_title("Secuencia U(n) - primeros 200 valores")
        g1.set_xlabel("n")
        g1.set_ylabel("U(n)")
        g2.scatter(u[:-1], u[1:], s=1)
        g2.set_title("U(n) vs U(n+1) - 10 000 valores")
        g2.set_xlabel("U(n)")
        g2.set_ylabel("U(n+1)")
        fig.tight_layout()
        fig.savefig(ruta)
        self.vista.mensaje(f"Gráfica guardada en {ruta}")

    def ejecutar(self):
        v = self.vista

        # 1 y 2. Generar 10 000 valores con los parámetros de la guía
        v.titulo("LCG en PYTHON")
        gen = GeneradorLCG(self.a, self.c, self.m, self.semilla)
        v.parametros(gen)
        datos = self.generar(gen, self.cantidad)
        self.guardar_csv(datos, self.resultados / "lcg_python.csv")
        v.mensaje(f"Se generaron {len(datos)} valores -> resultados/lcg_python.csv")

        # 4. Primeras 20 observaciones
        v.titulo("Primeras 20 observaciones")
        v.tabla(datos[:20])
        media = sum(u for _, _, u in datos) / len(datos)
        v.mensaje(f"\nMedia de U: {media:.5f} (ideal 0.5)")

        # 5. Graficar
        v.titulo("Gráfica")
        self.graficar(datos, self.resultados / "grafica_python.png")

        # 6. Analizar el período
        v.titulo("Análisis del período")
        periodo = self.calcular_periodo(GeneradorLCG(self.a, self.c, self.m, self.semilla), self.cantidad)
        v.periodo("Parámetros de la guía", periodo, self.cantidad)
        v.mensaje(f"Cumple Hull-Dobell (período completo = 2^32): {self.cumple_hull_dobell(self.a, self.c, self.m)}")
        periodo = self.calcular_periodo(GeneradorLCG(5, 3, 16, 7), self.cantidad)
        v.periodo("Parámetros adecuados  a=5, c=3, m=16", periodo, self.cantidad)
        periodo = self.calcular_periodo(GeneradorLCG(4, 2, 16, 1), self.cantidad)
        v.periodo("Parámetros inadecuados a=4, c=2, m=16", periodo, self.cantidad)

        # 7 y 8. Cambiar la semilla y comparar
        v.titulo(f"Cambio de semilla: {self.semilla} vs {self.otra_semilla}")
        otros = self.generar(GeneradorLCG(self.a, self.c, self.m, self.otra_semilla), 20)
        v.comparar_semillas(datos[:20], otros, self.semilla, self.otra_semilla)
