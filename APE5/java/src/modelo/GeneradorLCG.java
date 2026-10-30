package modelo;

/** Modelo del Generador Congruencial Lineal: X(n+1) = (a * X(n) + c) mod m */
public class GeneradorLCG {
    public final long a;
    public final long c;
    public final long m;
    public final long semilla;
    private long x;

    public GeneradorLCG(long a, long c, long m, long semilla) {
        this.a = a;
        this.c = c;
        this.m = m;
        this.semilla = semilla;
        this.x = semilla;
    }

    /** Calcula el siguiente X(n+1). */
    public long siguiente() {
        x = (a * x + c) % m;
        return x;
    }

    public long getX() {
        return x;
    }
}
