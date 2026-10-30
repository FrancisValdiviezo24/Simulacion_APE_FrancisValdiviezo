import controlador.ControladorLCG;
import java.nio.file.Path;
import java.util.Locale;

public class Main {
    public static void main(String[] args) throws Exception {
        // Configuración de la práctica (parámetros de la guía)
        long a = 1664525L;
        long c = 1013904223L;
        long m = 4294967296L; // 2^32
        long semilla = 12345L;
        long otraSemilla = 54321L;
        int cantidad = 10000;
        Path resultados = Path.of("resultados");

        Locale.setDefault(Locale.US); // decimales con punto, igual que Python
        new ControladorLCG(a, c, m, semilla, otraSemilla, cantidad, resultados).ejecutar();
    }
}
