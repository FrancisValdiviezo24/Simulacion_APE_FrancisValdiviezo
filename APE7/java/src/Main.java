import controlador.ControladorSimulacion;
import modelo.Resultado;
import vista.VistaConsola;
import java.nio.file.Path;

public class Main {
    public static void main(String[] args) throws Exception {
        // Toda la configuracion del experimento se cambia aqui.
        int[] cantidades = {1000, 10000, 100000, 1000000};
        long semilla = 12345;
        long multiplicador = 16807;
        long modulo = 2147483647;
        int intervalos = 10;
        int puntosVisibles = 2000;
        int registros = 100;
        double alfa = 0.05;
        double criticoUniformidad = 16.918977604620448; // 9 grados de libertad
        double criticoCirculo = 3.841458820694124; // 1 grado de libertad
        Path salida = Path.of("resultados"); // Ejecutar desde la carpeta java.

        ControladorSimulacion controlador = new ControladorSimulacion();
        VistaConsola vista = new VistaConsola();
        Resultado[] resultados = new Resultado[cantidades.length];
        vista.encabezado(alfa, semilla);
        for (int i = 0; i < cantidades.length; i++) {
            resultados[i] = controlador.simular(cantidades[i], semilla, multiplicador,
                    modulo, intervalos, puntosVisibles, registros);
            vista.mostrar(resultados[i], criticoUniformidad, criticoCirculo);
        }
        vista.guardar(resultados, salida, criticoUniformidad, criticoCirculo, semilla,
                multiplicador, modulo, alfa);
    }
}
