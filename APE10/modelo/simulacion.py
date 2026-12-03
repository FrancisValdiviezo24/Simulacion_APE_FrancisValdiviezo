import numpy as np


def generar_muestras(objetivo, propuesta, punto_maximo, cantidad, azar,
                     aceptacion_teorica):
    # El cociente máximo permite fijar la constante de la envolvente.
    log_constante = max(
        objetivo.logpdf(punto_maximo) - propuesta.logpdf(punto_maximo),
        -np.log(aceptacion_teorica),
    )
    muestras = np.empty(cantidad)
    guardadas = intentos = 0

    while guardadas < cantidad:
        pendientes = cantidad - guardadas
        candidatos = propuesta.rvs(size=pendientes, random_state=azar)
        probabilidad = np.exp(
            objetivo.logpdf(candidatos) - propuesta.logpdf(candidatos) - log_constante
        )
        aceptadas = candidatos[azar.random(pendientes) < probabilidad]
        muestras[guardadas:guardadas + aceptadas.size] = aceptadas
        guardadas += aceptadas.size
        intentos += pendientes

    return muestras, intentos, np.exp(-log_constante)


def calcular_estadisticas(muestras, distribucion):
    return {
        "Media teórica": distribucion.mean(),
        "Media experimental": muestras.mean(),
        "Varianza teórica": distribucion.var(),
        "Varianza experimental": muestras.var(ddof=1),
        "Desv. teórica": distribucion.std(),
        "Desv. experimental": muestras.std(ddof=1),
    }
