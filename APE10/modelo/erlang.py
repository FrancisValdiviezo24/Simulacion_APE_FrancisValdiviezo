from scipy.stats import erlang, expon


class Erlang:
    nombre = "Erlang"

    def __init__(self, etapas, tasa, eje_x):
        self.objetivo = erlang(etapas, scale=1 / tasa)
        tasa_propuesta = tasa / max(2, etapas)
        self.propuesta = expon(scale=1 / tasa_propuesta)
        # Punto donde es máximo el cociente de densidades Erlang y exponencial.
        self.punto_maximo = (etapas - 1) / (tasa - tasa_propuesta)
        self.eje_x = eje_x
