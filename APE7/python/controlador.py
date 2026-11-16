"""Generacion pseudoaleatoria, Monte Carlo y estadistica."""
import math
import time
from modelo import Generador, Resultado


def siguiente(generador):
    generador.estado = (generador.multiplicador * generador.estado) % generador.modulo
    return generador.estado / generador.modulo


def simular(cantidad, semilla, multiplicador, modulo, intervalos, puntos_visibles, registros):
    if (cantidad < intervalos * 5 or intervalos != 10 or not 0 < semilla < modulo
            or puntos_visibles < 1 or not 1 <= registros <= cantidad):
        raise ValueError("Revise N, semilla y configuracion de graficas.")
    resultado = Resultado(cantidad, intervalos)
    generador = Generador(semilla, multiplicador, modulo)
    registro = 0
    inicio = time.perf_counter()
    for i in range(1, cantidad + 1):
        x = siguiente(generador)
        y = siguiente(generador)
        if x * x + y * y <= 1:
            resultado.dentro += 1
        resultado.frecuencias[int(x * intervalos)] += 1
        if i <= puntos_visibles:
            resultado.puntos_x.append(x)
            resultado.puntos_y.append(y)
        if registro < registros and i == (registro + 1) * cantidad // registros:
            resultado.pasos.append(i)
            resultado.estimaciones.append(4.0 * resultado.dentro / i)
            registro += 1
    resultado.segundos = time.perf_counter() - inicio
    resultado.pi = 4.0 * resultado.dentro / cantidad
    resultado.error = abs(resultado.pi - math.pi)
    esperado = cantidad / intervalos
    for observado in resultado.frecuencias:
        resultado.chi_uniformidad += (observado - esperado) ** 2 / esperado
    esperado_dentro = cantidad * math.pi / 4
    esperado_fuera = cantidad - esperado_dentro
    resultado.chi_circulo = ((resultado.dentro - esperado_dentro) ** 2 / esperado_dentro
                            + (cantidad - resultado.dentro - esperado_fuera) ** 2 / esperado_fuera)
    return resultado
