from pathlib import Path

from numpy.random import default_rng
from controlador.simulacion import ejecutar
from modelo.beta import Beta
from modelo.erlang import Erlang
from modelo.uniforme import Uniforme


def main():
    cantidad = 10_000
    semilla = 42
    intervalos_histograma = 35
    carpeta_graficos = Path(__file__).resolve().parent / "graficos"
    mostrar_graficos = False
    aceptacion_teorica = 0.50

    # Pausa de 2 a 8 segundos para repartir los reintentos en el tiempo.
    minimo, maximo = 2, 8

    # Proporción de uso de CPU: estos parámetros favorecen valores bajos.
    alfa, beta_forma = 2, 3

    # Solicitud con tres etapas independientes de dos segundos en promedio.
    etapas, tasa = 3, 0.5

    distribuciones = [
        Uniforme(minimo, maximo, "Tiempo entre reintentos (s)"),
        Beta(alfa, beta_forma, "Proporción de uso de CPU"),
        Erlang(etapas, tasa, "Tiempo de procesamiento (s)"),
    ]

    ejecutar(
        distribuciones, cantidad, default_rng(semilla), aceptacion_teorica,
        intervalos_histograma, carpeta_graficos, mostrar_graficos,
    )


if __name__ == "__main__":
    main()
