package controlador;

import java.io.IOException;
import java.io.PrintWriter;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.ArrayList;
import java.util.HashMap;
import java.util.List;
import java.util.Map;
import modelo.GeneradorLCG;
import vista.VistaTerminal;

/** Lógica de la práctica: generar, analizar, guardar y comparar. */
public class ControladorLCG {
    private final long a;
    private final long c;
    private final long m;
    private final long semilla;
    private final long otraSemilla;
    private final int cantidad;
    private final Path resultados;
    private final VistaTerminal vista = new VistaTerminal();

    public ControladorLCG(long a, long c, long m, long semilla, long otraSemilla, int cantidad, Path resultados) {
        this.a = a;
        this.c = c;
        this.m = m;
        this.semilla = semilla;
        this.otraSemilla = otraSemilla;
        this.cantidad = cantidad;
        this.resultados = resultados;
    }

    /** Devuelve una lista de {n, X(n)}. */
    public List<long[]> generar(GeneradorLCG gen, int cantidad) {
        List<long[]> datos = new ArrayList<>();
        for (int n = 1; n <= cantidad; n++) {
            datos.add(new long[]{n, gen.siguiente()});
        }
        return datos;
    }

    /** Genera hasta 'limite' números y busca cuándo se repite un valor. */
    public Long calcularPeriodo(GeneradorLCG gen, int limite) {
        Map<Long, Integer> vistos = new HashMap<>();
        vistos.put(gen.getX(), 0);
        for (int n = 1; n <= limite; n++) {
            long x = gen.siguiente();
            if (vistos.containsKey(x)) {
                return (long) (n - vistos.get(x));
            }
            vistos.put(x, n);
        }
        return null; // no se repitió dentro del límite
    }

    /** Condiciones para tener período completo (= m) cuando m es potencia de 2. */
    public boolean cumpleHullDobell(long a, long c, long m) {
        return mcd(c, m) == 1 && (a - 1) % 2 == 0 && (a - 1) % 4 == 0;
    }

    private long mcd(long x, long y) {
        return y == 0 ? x : mcd(y, x % y);
    }

    public void guardarCsv(List<long[]> datos, long m, Path ruta) throws IOException {
        Files.createDirectories(resultados);
        try (PrintWriter out = new PrintWriter(Files.newBufferedWriter(ruta))) {
            out.println("n,X,U");
            for (long[] fila : datos) {
                out.printf("%d,%d,%.10f%n", fila[0], fila[1], (double) fila[1] / m);
            }
        }
    }

    /** Lee la columna X del CSV generado por Python. */
    public List<Long> leerCsvPython(Path ruta, int cantidad) throws IOException {
        List<Long> valores = new ArrayList<>();
        List<String> lineas = Files.readAllLines(ruta);
        for (int i = 1; i <= cantidad && i < lineas.size(); i++) {
            valores.add(Long.parseLong(lineas.get(i).split(",")[1]));
        }
        return valores;
    }

    public void ejecutar() throws IOException {
        VistaTerminal v = vista;

        // 3. Mismo algoritmo en Java
        v.titulo("LCG en JAVA");
        GeneradorLCG gen = new GeneradorLCG(a, c, m, semilla);
        v.parametros(gen);
        List<long[]> datos = generar(gen, cantidad);
        guardarCsv(datos, m, resultados.resolve("lcg_java.csv"));
        v.mensaje("Se generaron " + datos.size() + " valores -> resultados/lcg_java.csv");

        // 4. Primeras 20 observaciones
        v.titulo("Primeras 20 observaciones");
        v.tabla(datos.subList(0, 20), m);
        double suma = 0;
        for (long[] fila : datos) suma += (double) fila[1] / m;
        v.mensaje(String.format("%nMedia de U: %.5f (ideal 0.5)", suma / datos.size()));

        // 6. Analizar el período
        v.titulo("Análisis del período");
        v.periodo("Parámetros de la guía", calcularPeriodo(new GeneradorLCG(a, c, m, semilla), cantidad), cantidad);
        v.mensaje("Cumple Hull-Dobell (período completo = 2^32): " + cumpleHullDobell(a, c, m));
        v.periodo("Parámetros adecuados  a=5, c=3, m=16", calcularPeriodo(new GeneradorLCG(5, 3, 16, 7), cantidad), cantidad);
        v.periodo("Parámetros inadecuados a=4, c=2, m=16", calcularPeriodo(new GeneradorLCG(4, 2, 16, 1), cantidad), cantidad);

        // 7 y 8. Cambiar la semilla y comparar
        v.titulo("Cambio de semilla: " + semilla + " vs " + otraSemilla);
        List<long[]> otros = generar(new GeneradorLCG(a, c, m, otraSemilla), 20);
        v.compararSemillas(datos.subList(0, 20), otros, m, semilla, otraSemilla);

        // Comparación Python vs Java
        v.titulo("Comparación Python vs Java (primeras 20)");
        Path csvPython = resultados.resolve("lcg_python.csv");
        if (!Files.exists(csvPython)) {
            v.mensaje("No existe resultados/lcg_python.csv: ejecute primero Python");
            return;
        }
        v.compararLenguajes(datos.subList(0, 20), leerCsvPython(csvPython, 20), m);
        List<Long> todosPython = leerCsvPython(csvPython, cantidad);
        int iguales = 0;
        for (int i = 0; i < todosPython.size(); i++) {
            if (todosPython.get(i) == datos.get(i)[1]) iguales++;
        }
        v.mensaje("\nValores iguales en las " + cantidad + " observaciones: " + iguales + " de " + todosPython.size());
    }
}
