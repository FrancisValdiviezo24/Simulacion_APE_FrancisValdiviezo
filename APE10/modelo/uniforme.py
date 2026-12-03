from scipy.stats import uniform


class Uniforme:
    nombre = "Uniforme"

    def __init__(self, minimo, maximo, eje_x):
        self.objetivo = uniform(loc=minimo, scale=maximo - minimo)
        self.propuesta = self.objetivo
        self.punto_maximo = minimo
        self.eje_x = eje_x
