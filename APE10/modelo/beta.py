from scipy.stats import beta, uniform


class Beta:
    nombre = "Beta"

    def __init__(self, alfa, beta_forma, eje_x):
        if alfa <= 1 or beta_forma <= 1:
            raise ValueError("Esta propuesta uniforme requiere alfa y beta mayores que 1.")

        self.objetivo = beta(alfa, beta_forma)
        self.propuesta = uniform()
        # Con una propuesta uniforme, el cociente es máximo en la moda.
        self.punto_maximo = (alfa - 1) / (alfa + beta_forma - 2)
        self.eje_x = eje_x
