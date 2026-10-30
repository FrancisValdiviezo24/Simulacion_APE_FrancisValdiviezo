class GeneradorLCG:
    """Modelo del Generador Congruencial Lineal: X(n+1) = (a * X(n) + c) mod m"""

    def __init__(self, a, c, m, semilla):
        self.a = a
        self.c = c
        self.m = m
        self.semilla = semilla
        self.x = semilla

    def siguiente(self):
        """Calcula el siguiente X(n+1)."""
        self.x = (self.a * self.x + self.c) % self.m
        return self.x
