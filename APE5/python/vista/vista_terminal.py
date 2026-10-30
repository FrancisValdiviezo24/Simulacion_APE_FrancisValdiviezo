class VistaTerminal:
    """Muestra los resultados en la terminal."""

    def titulo(self, texto):
        print("\n" + "=" * 60)
        print(texto)
        print("=" * 60)

    def mensaje(self, texto):
        print(texto)

    def parametros(self, gen):
        print(f"a = {gen.a}, c = {gen.c}, m = {gen.m}, semilla = {gen.semilla}")

    def tabla(self, datos):
        print(f"{'n':>4} {'X(n)':>12} {'U(n)':>12}")
        for n, x, u in datos:
            print(f"{n:>4} {x:>12} {u:>12.8f}")

    def periodo(self, nombre, periodo, limite):
        if periodo is None:
            print(f"{nombre}: no se repitió ningún valor en {limite} números")
        else:
            print(f"{nombre}: período = {periodo}")

    def comparar_semillas(self, datos1, datos2, semilla1, semilla2):
        print(f"{'n':>4} {'U semilla ' + str(semilla1):>18} {'U semilla ' + str(semilla2):>18}")
        for (n, _, u1), (_, _, u2) in zip(datos1, datos2):
            print(f"{n:>4} {u1:>18.8f} {u2:>18.8f}")
