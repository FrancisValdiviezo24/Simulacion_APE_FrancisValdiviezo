package controlador;

import modelo.Generador;
import modelo.Resultado;

public class ControladorSimulacion {
    public double siguiente(Generador generador) {
        generador.estado = (generador.multiplicador * generador.estado) % generador.modulo;
        return (double) generador.estado / generador.modulo;
    }

    public Resultado simular(int cantidad, long semilla, long multiplicador,
            long modulo, int intervalos, int puntosVisibles, int registros) {
        if (cantidad < intervalos * 5 || intervalos != 10 || semilla <= 0 || semilla >= modulo
                || puntosVisibles < 1 || registros < 1 || registros > cantidad) {
            throw new IllegalArgumentException("Revise N, semilla y configuracion de graficas.");
        }
        Resultado resultado = new Resultado();
        resultado.cantidad = cantidad;
        resultado.frecuencias = new int[intervalos];
        resultado.puntosX = new double[Math.min(puntosVisibles, cantidad)];
        resultado.puntosY = new double[resultado.puntosX.length];
        resultado.pasos = new int[registros];
        resultado.estimaciones = new double[registros];
        Generador generador = new Generador(semilla, multiplicador, modulo);
        int registro = 0;
        long inicio = System.nanoTime();
        for (int i = 1; i <= cantidad; i++) {
            double x = siguiente(generador);
            double y = siguiente(generador);
            if (x * x + y * y <= 1) resultado.dentro++;
            resultado.frecuencias[(int) (x * intervalos)]++;
            if (i <= resultado.puntosX.length) {
                resultado.puntosX[i - 1] = x;
                resultado.puntosY[i - 1] = y;
            }
            if (registro < registros && i == (long) (registro + 1) * cantidad / registros) {
                resultado.pasos[registro] = i;
                resultado.estimaciones[registro] = 4.0 * resultado.dentro / i;
                registro++;
            }
        }
        resultado.segundos = (System.nanoTime() - inicio) / 1e9;
        resultado.pi = 4.0 * resultado.dentro / cantidad;
        resultado.error = Math.abs(resultado.pi - Math.PI);
        double esperado = (double) cantidad / intervalos;
        for (int observado : resultado.frecuencias) {
            resultado.chiUniformidad += Math.pow(observado - esperado, 2) / esperado;
        }
        double esperadoDentro = cantidad * Math.PI / 4;
        double esperadoFuera = cantidad - esperadoDentro;
        resultado.chiCirculo = Math.pow(resultado.dentro - esperadoDentro, 2) / esperadoDentro
                + Math.pow(cantidad - resultado.dentro - esperadoFuera, 2) / esperadoFuera;
        return resultado;
    }
}
