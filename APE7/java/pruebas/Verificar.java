import modelo.Generador;
import modelo.Resultado;
import controlador.ControladorSimulacion;

public class Verificar {
    public static void main(String[] args) {
        ControladorSimulacion controlador = new ControladorSimulacion();
        Generador generador = new Generador(1, 16807, 2147483647);
        long[] esperados = {16807, 282475249, 1622650073, 984943658, 1144108930};
        for (long esperado : esperados) {
            double u = controlador.siguiente(generador);
            if (generador.estado != esperado || u <= 0 || u >= 1)
                throw new AssertionError("Secuencia incorrecta");
        }
        Resultado r = controlador.simular(1000, 12345, 16807, 2147483647, 10, 20, 10);
        if (r.dentro != 780 || Math.abs(r.chiUniformidad - 8.8) > 1e-12)
            throw new AssertionError("Resultado de referencia incorrecto");
        int total = 0;
        for (int frecuencia : r.frecuencias) total += frecuencia;
        if (total != 1000 || r.estimaciones[9] != r.pi)
            throw new AssertionError("Conteos o convergencia incorrectos");
        System.out.println("Java: secuencia conocida, conteos y escenario de referencia correctos.");
    }
}
