package modelo;

/** Estado del generador. La logica esta en el controlador. */
public class Generador {
    public long estado;
    public long multiplicador;
    public long modulo;

    public Generador(long semilla, long multiplicador, long modulo) {
        this.estado = semilla;
        this.multiplicador = multiplicador;
        this.modulo = modulo;
    }
}
