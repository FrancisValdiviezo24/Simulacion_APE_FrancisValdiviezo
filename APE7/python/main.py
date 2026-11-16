from controlador import simular
from vista import mostrar, guardar


def main():
    # Toda la configuracion del experimento se cambia aqui.
    cantidades = [1000, 10000, 100000, 1000000]
    semilla = 12345
    multiplicador = 16807
    modulo = 2147483647
    intervalos = 10
    puntos_visibles = 2000
    registros = 100
    alfa = 0.05
    critico_uniformidad = 16.918977604620448  # 9 grados de libertad
    critico_circulo = 3.841458820694124  # 1 grado de libertad
    salida = "resultados"  # Ejecutar desde la carpeta python.

    resultados = []
    for cantidad in cantidades:
        resultados.append(simular(cantidad, semilla, multiplicador, modulo,
                                  intervalos, puntos_visibles, registros))
    mostrar(resultados, alfa, semilla, critico_uniformidad, critico_circulo)
    guardar(resultados, salida, critico_uniformidad, critico_circulo,
            semilla, multiplicador, modulo, alfa)


if __name__ == "__main__":
    main()
