from pathlib import Path

from controlador.controlador_lcg import ControladorLCG

# Configuración de la práctica (parámetros de la guía)
A = 1664525
C = 1013904223
M = 2 ** 32
SEMILLA = 12345
OTRA_SEMILLA = 54321
CANTIDAD = 10000
RESULTADOS = Path(__file__).resolve().parent.parent / "resultados"

if __name__ == "__main__":
    ControladorLCG(A, C, M, SEMILLA, OTRA_SEMILLA, CANTIDAD, RESULTADOS).ejecutar()
