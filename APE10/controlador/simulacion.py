from modelo.simulacion import calcular_estadisticas, generar_muestras
from vista.resultados import graficar, mostrar_resultados


def ejecutar(distribuciones, cantidad, azar, aceptacion_teorica,
             intervalos, carpeta, mostrar):
    carpeta.mkdir(parents=True, exist_ok=True)
    resultados = []

    for distribucion in distribuciones:
        muestras, intentos, tasa_teorica = generar_muestras(
            distribucion.objetivo, distribucion.propuesta, distribucion.punto_maximo,
            cantidad, azar, aceptacion_teorica,
        )
        resultados.append({
            "Distribución": distribucion.nombre,
            **calcular_estadisticas(muestras, distribucion.objetivo),
            "Intentos": intentos,
            "Acept. teórica (%)": 100 * tasa_teorica,
            "Acept. experimental (%)": 100 * cantidad / intentos,
        })
        graficar(
            distribucion.nombre, distribucion.eje_x, muestras, distribucion.objetivo,
            intervalos, carpeta, mostrar,
        )

    mostrar_resultados(resultados, cantidad, aceptacion_teorica, carpeta)
