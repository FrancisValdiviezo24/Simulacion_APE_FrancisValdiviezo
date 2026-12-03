import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


def mostrar_resultados(resultados, cantidad, aceptacion_teorica, carpeta):
    print(f"{cantidad:,} muestras por distribución")
    print(f"Aceptación de referencia: {aceptacion_teorica:.0%}")
    print(pd.DataFrame(resultados).to_string(index=False, float_format="{:.4f}".format))
    print(f"Gráficos guardados en {carpeta}")


def graficar(nombre, eje_x, muestras, distribucion, intervalos, carpeta, mostrar):
    limite_inferior, limite_superior = distribucion.support()
    if not np.isfinite(limite_superior):
        limite_superior = max(muestras.max(), distribucion.ppf(0.999))
    valores = np.linspace(limite_inferior, limite_superior, 500)

    figura, eje = plt.subplots()
    eje.hist(muestras, bins=intervalos, density=True, alpha=0.5, label="Muestras")
    eje.plot(valores, distribucion.pdf(valores), label="Densidad teórica")
    eje.axvline(muestras.mean(), color="tab:orange", linestyle="--",
                label="Media experimental")
    eje.axvline(distribucion.mean(), color="tab:green", linestyle=":",
                label="Media teórica")
    eje.set(title=f"Distribución {nombre}", xlabel=eje_x, ylabel="Densidad")
    eje.grid(alpha=0.25)
    eje.legend()
    figura.tight_layout()
    figura.savefig(carpeta / f"{nombre.lower()}.png", dpi=150)
    if mostrar:
        plt.show()
    plt.close(figura)
