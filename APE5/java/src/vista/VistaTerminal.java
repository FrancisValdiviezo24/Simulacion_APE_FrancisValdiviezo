package vista;

import java.util.List;
import modelo.GeneradorLCG;

/** Muestra los resultados en la terminal. */
public class VistaTerminal {

    public void titulo(String texto) {
        System.out.println("\n" + "=".repeat(60));
        System.out.println(texto);
        System.out.println("=".repeat(60));
    }

    public void mensaje(String texto) {
        System.out.println(texto);
    }

    public void parametros(GeneradorLCG gen) {
        System.out.printf("a = %d, c = %d, m = %d, semilla = %d%n", gen.a, gen.c, gen.m, gen.semilla);
    }

    /** Cada fila de datos es {n, X(n)}; U(n) = X(n) / m. */
    public void tabla(List<long[]> datos, long m) {
        System.out.printf("%4s %12s %12s%n", "n", "X(n)", "U(n)");
        for (long[] fila : datos) {
            System.out.printf("%4d %12d %12.8f%n", fila[0], fila[1], (double) fila[1] / m);
        }
    }

    public void periodo(String nombre, Long periodo, int limite) {
        if (periodo == null) {
            System.out.printf("%s: no se repitió ningún valor en %d números%n", nombre, limite);
        } else {
            System.out.printf("%s: período = %d%n", nombre, periodo);
        }
    }

    public void compararSemillas(List<long[]> datos1, List<long[]> datos2, long m, long s1, long s2) {
        System.out.printf("%4s %18s %18s%n", "n", "U semilla " + s1, "U semilla " + s2);
        for (int i = 0; i < datos1.size(); i++) {
            System.out.printf("%4d %18.8f %18.8f%n", datos1.get(i)[0],
                    (double) datos1.get(i)[1] / m, (double) datos2.get(i)[1] / m);
        }
    }

    public void compararLenguajes(List<long[]> java, List<Long> python, long m) {
        System.out.printf("%4s %12s %12s %12s %8s%n", "n", "X Python", "X Java", "U(n)", "¿Igual?");
        for (int i = 0; i < java.size(); i++) {
            long xj = java.get(i)[1];
            long xp = python.get(i);
            System.out.printf("%4d %12d %12d %12.8f %8s%n", java.get(i)[0], xp, xj,
                    (double) xj / m, xp == xj ? "Sí" : "No");
        }
    }
}
