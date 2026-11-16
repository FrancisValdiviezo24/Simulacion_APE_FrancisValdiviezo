"""Clases que guardan los datos del experimento."""


class Generador:
    def __init__(self, semilla, multiplicador, modulo):
        self.estado = semilla
        self.multiplicador = multiplicador
        self.modulo = modulo


class Resultado:
    def __init__(self, cantidad, intervalos):
        self.cantidad = cantidad
        self.dentro = 0
        self.pi = 0.0
        self.error = 0.0
        self.segundos = 0.0
        self.chi_uniformidad = 0.0
        self.chi_circulo = 0.0
        self.frecuencias = [0] * intervalos
        self.puntos_x = []
        self.puntos_y = []
        self.pasos = []
        self.estimaciones = []
