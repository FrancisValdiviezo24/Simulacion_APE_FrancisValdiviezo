package vista;

import modelo.Resultado;
import java.nio.file.Files;
import java.nio.file.Path;
import java.nio.charset.StandardCharsets;
import java.util.Locale;
import java.awt.Color;
import java.awt.Font;
import java.awt.Graphics2D;
import java.awt.RenderingHints;
import java.awt.image.BufferedImage;
import java.awt.geom.Ellipse2D;
import java.awt.geom.Line2D;
import java.awt.geom.Arc2D;
import java.awt.geom.Rectangle2D;
import javax.imageio.ImageIO;

/** Salidas por consola, CSV y PNG; no abre ventanas. */
public class VistaConsola {
    private String numero(double valor) { return String.format(Locale.US, "%.8f", valor); }

    public void encabezado(double alfa, long semilla) {
        System.out.println("JAVA | Monte Carlo | semilla=" + semilla + " | alfa=" + alfa);
        System.out.println("N         Pi estimado    Error          Segundos       Chi U(9 gl)   Chi circulo(1 gl)");
    }

    public void mostrar(Resultado r, double criticoU, double criticoC) {
        System.out.printf(Locale.US, "%-9d %.8f     %.8f     %.8f     %.5f       %.5f%n",
                r.cantidad, r.pi, r.error, r.segundos, r.chiUniformidad, r.chiCirculo);
        System.out.println("          Uniformidad: " + decision(r.chiUniformidad, criticoU)
                + " | Circulo: " + decision(r.chiCirculo, criticoC));
    }

    private String decision(double chi, double critico) {
        return chi > critico ? "Se rechaza H0" : "No se rechaza H0";
    }

    public void guardar(Resultado[] resultados, Path salida, double criticoU, double criticoC,
            long semilla, long multiplicador, long modulo, double alfa) throws Exception {
        Files.createDirectories(salida);
        StringBuilder tabla = new StringBuilder("n,dentro,pi,error,segundos,chi_uniformidad,chi_circulo\n");
        StringBuilder frecuencias = new StringBuilder("n,intervalo,inferior,superior,observado,esperado\n");
        for (Resultado r : resultados) {
            tabla.append(r.cantidad).append(',').append(r.dentro).append(',').append(r.pi).append(',')
                    .append(r.error).append(',').append(r.segundos).append(',')
                    .append(r.chiUniformidad).append(',').append(r.chiCirculo).append('\n');
            for (int i = 0; i < r.frecuencias.length; i++) {
                frecuencias.append(r.cantidad).append(',').append(i).append(',').append(i / 10.0)
                        .append(',').append((i + 1) / 10.0).append(',').append(r.frecuencias[i])
                        .append(',').append(r.cantidad / 10.0).append('\n');
            }
            grafica(r, salida, criticoU, criticoC);
        }
        Files.writeString(salida.resolve("resumen.csv"), tabla, StandardCharsets.UTF_8);
        Files.writeString(salida.resolve("frecuencias.csv"), frecuencias, StandardCharsets.UTF_8);
        Files.writeString(salida.resolve("configuracion.csv"),
                "semilla,multiplicador,modulo,intervalos,alfa\n" + semilla + "," + multiplicador
                + "," + modulo + ",10," + alfa + "\n");
        System.out.println("Resultados y graficas PNG: " + salida.toAbsolutePath());
    }

    private void texto(Graphics2D dibujo, double x, double y, String texto) {
        dibujo.setColor(Color.decode("#15253c"));
        dibujo.drawString(texto, (float) x, (float) y);
    }

    private void linea(Graphics2D dibujo, double x1, double y1, double x2, double y2, String color) {
        dibujo.setColor(Color.decode(color));
        dibujo.draw(new Line2D.Double(x1, y1, x2, y2));
    }

    private void grafica(Resultado r, Path salida, double criticoU, double criticoC) throws Exception {
        // Java 2D dibuja en memoria y ImageIO guarda el PNG sin abrir ventanas.
        BufferedImage imagen = new BufferedImage(1800, 1350, BufferedImage.TYPE_INT_RGB);
        Graphics2D s = imagen.createGraphics();
        s.scale(1.5, 1.5);
        s.setRenderingHint(RenderingHints.KEY_ANTIALIASING, RenderingHints.VALUE_ANTIALIAS_ON);
        s.setRenderingHint(RenderingHints.KEY_TEXT_ANTIALIASING, RenderingHints.VALUE_TEXT_ANTIALIAS_ON);
        s.setColor(Color.decode("#f6f8fc"));
        s.fillRect(0, 0, 1200, 900);
        s.setFont(new Font("SansSerif", Font.PLAIN, 16));
        texto(s, 35, 35, "JAVA - Monte Carlo para estimar pi | N = " + r.cantidad);
        texto(s, 60, 72, "Puntos: primeros " + r.puntosX.length + " de " + r.cantidad);
        linea(s, 60, 370, 340, 370, "#555"); linea(s, 60, 370, 60, 90, "#555");
        for (int i = 0; i < r.puntosX.length; i++) {
            double x = r.puntosX[i], y = r.puntosY[i];
            s.setColor(x*x+y*y <= 1 ? new Color(20, 125, 146, 128) : new Color(215, 107, 57, 128));
            s.fill(new Ellipse2D.Double(60 + 280*x - 1.5, 370 - 280*y - 1.5, 3, 3));
        }
        s.setColor(Color.BLACK);
        s.draw(new Arc2D.Double(-220, 90, 560, 560, 0, 90, Arc2D.OPEN));
        texto(s, 50, 393, "0"); texto(s, 335, 393, "1 (x)"); texto(s, 20, 95, "1 y");
        texto(s, 60, 420, "Azul: dentro | Naranja: fuera");
        texto(s, 640, 72, "Convergencia de pi (rojo: valor teorico)");
        double minimo = Math.PI, maximo = Math.PI;
        for (double valor : r.estimaciones) { minimo = Math.min(minimo, valor); maximo = Math.max(maximo, valor); }
        double margen = Math.max(0.01, (maximo - minimo) * 0.1);
        minimo -= margen; maximo += margen;
        linea(s, 640, 370, 1120, 370, "#555"); linea(s, 640, 370, 640, 95, "#555");
        double referencia = 370 - (Math.PI - minimo) / (maximo - minimo) * 270;
        linea(s, 640, referencia, 1120, referencia, "#d43b42");
        for (int i = 1; i < r.pasos.length; i++) {
            linea(s, 640 + 480.0*r.pasos[i-1]/r.cantidad, 370-(r.estimaciones[i-1]-minimo)/(maximo-minimo)*270,
                    640 + 480.0*r.pasos[i]/r.cantidad, 370-(r.estimaciones[i]-minimo)/(maximo-minimo)*270, "#147d92");
        }
        texto(s, 640, 395, "0"); texto(s, 800, 395, "Puntos acumulados");
        texto(s, 1060, 395, String.valueOf(r.cantidad));
        texto(s, 650, 420, "Rango vertical: " + numero(minimo) + " a " + numero(maximo));
        texto(s, 60, 475, "Uniformidad de X: 10 intervalos de igual amplitud");
        double mayor = r.cantidad / 10.0;
        for (int valor : r.frecuencias) mayor = Math.max(mayor, valor);
        mayor *= 1.15;
        for (int i = 0; i < 10; i++) {
            double alto = r.frecuencias[i] / mayor * 245;
            s.setColor(Color.decode("#147d92"));
            s.fill(new Rectangle2D.Double(65+i*48, 765-alto, 35, alto));
            texto(s, 65+i*48, 790, String.valueOf(i/10.0));
        }
        double esperadoY = 765 - (r.cantidad/10.0)/mayor*245;
        linea(s, 60, esperadoY, 545, esperadoY, "#d43b42");
        texto(s, 60, 820, "Rojo: frecuencia esperada = " + r.cantidad/10);
        texto(s, 60, 847, "Eje X: limite inferior | Eje Y: frecuencia (0 a " + (int)mayor + ")");
        texto(s, 640, 475, "Cuadro estadistico del escenario");
        String[] filas = {"Pi estimado: " + numero(r.pi), "Error absoluto: " + numero(r.error),
                "Tiempo del ciclo (s): " + numero(r.segundos), "Dentro / total: " + r.dentro + " / " + r.cantidad,
                "Chi uniformidad (9 gl): " + numero(r.chiUniformidad),
                "Critico: " + numero(criticoU) + " | " + decision(r.chiUniformidad, criticoU),
                "Chi circulo (1 gl): " + numero(r.chiCirculo),
                "Critico: " + numero(criticoC) + " | " + decision(r.chiCirculo, criticoC)};
        for (int i=0; i<filas.length; i++) texto(s, 640, 515+i*39, filas[i]);
        s.dispose();
        if (!ImageIO.write(imagen, "png", salida.resolve("escenario_" + r.cantidad + ".png").toFile())) {
            throw new java.io.IOException("No se pudo guardar la imagen PNG.");
        }
    }
}
