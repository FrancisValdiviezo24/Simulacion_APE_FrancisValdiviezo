"""Comprobaciones con una secuencia conocida y un escenario de referencia."""
from controlador import siguiente, simular
from modelo import Generador


def main():
    generador = Generador(1, 16807, 2147483647)
    esperados = [16807, 282475249, 1622650073, 984943658, 1144108930]
    for esperado in esperados:
        u = siguiente(generador)
        assert generador.estado == esperado and 0 < u < 1, "Secuencia incorrecta"
    r = simular(1000, 12345, 16807, 2147483647, 10, 20, 10)
    assert r.dentro == 780
    assert abs(r.chi_uniformidad - 8.8) < 1e-12
    assert sum(r.frecuencias) == 1000
    assert r.estimaciones[-1] == r.pi
    print("Python: secuencia conocida, conteos y escenario de referencia correctos.")


if __name__ == "__main__":
    main()
