# Práctica 7: estimación de π mediante Monte Carlo

El proyecto sigue el procedimiento de la guía: 1.000, 10.000, 100.000 y 1.000.000 de puntos. Incluye implementaciones en español, tablas estadísticas por lenguaje, comparación cruzada y una gráfica unificada por escenario. No abre interfaces gráficas.

**Instrucciones de ejecución por sistema operativo:**

- [Linux: ejecución completa en Bash](#inicio-rápido-en-linux)
- [Windows: ejecución con PowerShell](#ejecución-en-windows)
- [Linux: instalación y explicación paso a paso](#ejecución-en-linux)
- [Consultar los resultados](#consultar-los-resultados)

**Observación sobre la guía:** el criterio de evaluación menciona M/M/1, pero la teoría, el procedimiento, las variables y las preguntas se refieren a estimar π. Este proyecto implementa la estimación de π.

## Requisitos

| Herramienta | Versión requerida | Uso |
|---|---|---|
| Java JDK | 17 o superior | Compilar y ejecutar Java; debe incluir `javac` |
| Python | 3.10 o superior | Ejecutar Python y la comparación |
| Matplotlib | Según `python/requirements.txt` | Generar las imágenes de Python y la comparación |

Java utiliza únicamente bibliotecas del JDK. No se necesitan NumPy, Pandas ni SciPy. Las imágenes se guardan como **PNG** y el programa no abre ventanas; también puede ejecutarse en una terminal sin escritorio.

**Orden de ejecución:** Java → Python → comparación. Ejecutar de nuevo actualiza los archivos de resultados y las imágenes con los mismos nombres. La semilla mantiene los resultados numéricos; los tiempos pueden cambiar.

## Inicio rápido en Linux

Con el JDK y Python instalados, abre **Bash** y ejecuta este bloque. Cambia la primera ruta por la ubicación de tu carpeta `APE7`:

```bash
cd "/ruta/al/proyecto/APE7"

# Preparar el entorno de Python e instalar Matplotlib.
python3 -m venv .venv &&
source .venv/bin/activate &&
python -m pip install -r python/requirements.txt &&

# Compilar y ejecutar Java dentro de su carpeta.
(
    cd java &&
    mkdir -p bin &&
    javac -encoding UTF-8 -d bin src/Main.java src/modelo/Generador.java src/modelo/Resultado.java src/controlador/ControladorSimulacion.java src/vista/VistaConsola.java &&
    java -Djava.awt.headless=true -cp bin Main
) &&

# Ejecutar Python y comparar los resultados de ambos lenguajes.
(
    cd python &&
    python main.py &&
    python comparar.py
)
```

Los operadores `&&` detienen los siguientes pasos si un comando falla. Los paréntesis permiten entrar en las carpetas de cada lenguaje sin cambiar la ubicación de la terminal principal.

Al terminar, encontrarás las imágenes PNG y tablas en `java/resultados/`, `python/resultados/` y `comparativa/`. Más abajo está la sección [Ejecución en Linux](#ejecución-en-linux), con la instalación de requisitos y los comandos separados por fase.

## Ejecución en Windows

Utiliza **PowerShell**. Instala el JDK y Python si todavía no están disponibles y comprueba que sus comandos estén en `PATH`:

```powershell
java -version
javac -version
python --version
```

### 1. Abrir la carpeta del proyecto

Abre una terminal dentro de `APE7`. Si estás en otra ubicación, cambia a la ruta donde descargaste el proyecto:

```powershell
cd "C:\ruta\al\proyecto\APE7"
```

La carpeta correcta contiene `README.md`, `ejecutar_todo.ps1`, `java/` y `python/`.

### 2. Preparar Python

Crea y activa un entorno virtual para instalar las dependencias del proyecto:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r python/requirements.txt
```

Cuando vuelvas a abrir la terminal, activa nuevamente el entorno con `.\.venv\Scripts\Activate.ps1`. No necesitas volver a crearlo ni instalar las dependencias en cada ejecución.

### 3. Ejecutar todo

Desde la raíz `APE7`, con el entorno activo:

```powershell
.\ejecutar_todo.ps1
```

El script compila y ejecuta Java, ejecuta Python y genera la comparación entre ambos.

### Ejecución por fases

Si prefieres ejecutar cada parte por separado, empieza en la raíz `APE7` con el entorno activo:

```powershell
# Fase Java: el script compila antes de ejecutar.
.\java\ejecutar.ps1

# Fase Python: ejecutar dentro de su carpeta.
cd python
python main.py

# Comparación: ejecutar después de las dos simulaciones.
python comparar.py
cd ..
```

### Compilar Java manualmente

Como alternativa al script, desde la raíz `APE7`:

```powershell
cd java
New-Item -ItemType Directory -Force bin | Out-Null
javac -encoding UTF-8 -d bin src/Main.java src/modelo/Generador.java src/modelo/Resultado.java src/controlador/ControladorSimulacion.java src/vista/VistaConsola.java
java -Djava.awt.headless=true -cp bin Main
cd ..
```

Continúa con la fase Python y la comparación solo si Java compiló y terminó correctamente.

## Ejecución en Linux

Utiliza una terminal **Bash**. Comprueba las herramientas:

```bash
java -version
javac -version
python3 --version
```

Si necesitas instalarlas en Ubuntu 22.04 o posterior, puedes usar:

```bash
sudo apt update
sudo apt install openjdk-17-jdk python3 python3-venv python3-pip
```

En otras distribuciones, instala los paquetes equivalentes con su gestor y comprueba las versiones indicadas en los requisitos.

### 1. Abrir la carpeta y preparar Python

Sustituye la ruta del ejemplo por la ubicación de tu proyecto:

```bash
cd "/ruta/al/proyecto/APE7"
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r python/requirements.txt
```

En terminales nuevas, vuelve a la raíz `APE7` y activa el entorno con `source .venv/bin/activate`.

### 2. Compilar y ejecutar Java

Desde la raíz `APE7`:

```bash
cd java
mkdir -p bin
javac -encoding UTF-8 -d bin src/Main.java src/modelo/Generador.java src/modelo/Resultado.java src/controlador/ControladorSimulacion.java src/vista/VistaConsola.java
java -Djava.awt.headless=true -cp bin Main
cd ..
```

La opción `-Djava.awt.headless=true` permite generar las imágenes en memoria sin un entorno gráfico. Continúa con el siguiente paso solo si la compilación y ejecución terminaron correctamente.

### 3. Ejecutar Python y generar la comparación

Desde la raíz `APE7`, con el entorno virtual activo y Java ya ejecutado:

```bash
cd python
python main.py
python comparar.py
cd ..
```

Los archivos `.ps1` son scripts de PowerShell para Windows. En Linux, los comandos anteriores permiten ejecutar el proyecto directamente con Bash.

## Consultar los resultados

Las ubicaciones son las mismas en Windows y Linux:

| Carpeta | Contenido |
|---|---|
| `java/resultados/` | Tablas CSV y cuatro imágenes `escenario_N.png` de Java |
| `python/resultados/` | Tablas CSV y cuatro imágenes `escenario_N.png` de Python |
| `comparativa/` | `comparacion.csv`, cuatro imágenes `comparacion_N.png` y `conclusiones.txt` |

**Ejecuta `Main` dentro de `java/` y `main.py` dentro de `python/`.** Ambos guardan en una carpeta relativa llamada `resultados`. `comparar.py` busca esos archivos en las carpetas de cada lenguaje.

`comparar.py` requiere que ambos programas ya hayan generado sus resultados. Si los parámetros, escenarios o resultados no coinciden, informa el error. Los CSV usan coma como separador y punto decimal; se pueden importar en Excel o LibreOffice Calc.

## Solución de problemas

| Problema | Qué revisar |
|---|---|
| `java` o `javac` no se reconoce / `command not found` | Instalar el JDK completo, agregar su carpeta `bin` a `PATH` y abrir otra terminal. Un JRE por sí solo no incluye el compilador. |
| `python` no se reconoce en Windows | Comprobar `py --version`. Si el lanzador está disponible, crear el entorno con `py -3 -m venv .venv` y activarlo; después usar `python` dentro del entorno. |
| PowerShell bloquea `Activate.ps1` o `ejecutar_todo.ps1` | En esa terminal, ejecutar `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass` y repetir la activación y el comando. El ajuste dura solo esa sesión de PowerShell. |
| `No module named matplotlib` | Activar el entorno virtual y ejecutar `python -m pip install -r python/requirements.txt` desde la raíz. |
| Linux indica `externally-managed-environment` al instalar | Crear y activar `.venv` antes de instalar las dependencias. |
| Linux no permite crear el entorno virtual | Instalar el paquete `python3-venv` correspondiente a la versión de Python utilizada. |
| La comparación indica que falta un archivo | Ejecutar primero Java desde `java/` y Python desde `python/`; comprobar que existan ambos `resultados/resumen.csv`. |
| La comparación indica diferencias | Igualar la configuración de `Main.java` y `main.py`, recompilar Java y volver a ejecutar ambas simulaciones. |

Para salir del entorno virtual en cualquiera de los dos sistemas, ejecuta `deactivate`.

## Organización y configuración

| Ubicación | Responsabilidad |
|---|---|
| `java/src/Main.java` | Configuración y coordinación de la ejecución |
| `java/src/modelo/` | Clases de datos `Generador` y `Resultado`, sin lógica |
| `java/src/controlador/` | Generador, simulación y cálculos estadísticos |
| `java/src/vista/` | Consola, tablas CSV y gráficas PNG |
| `python/main.py` | Configuración y coordinación de Python |
| `python/modelo.py` | Clases de datos |
| `python/controlador.py` | Lógica de simulación |
| `python/vista.py` | Consola, CSV y gráficas PNG con Matplotlib |
| `python/comparar.py` | Comparación de los archivos de ambas ejecuciones |

Los parámetros del experimento están en `Main.java` y `main.py`: tamaños de muestra, semilla, constantes del generador, intervalos, cantidad de puntos visibles, registros de convergencia, nivel de significancia, valores críticos y carpeta de salida. Mantener iguales los parámetros en ambos lenguajes. Se configura alfa=0,05 y 10 intervalos; cambiar alfa exige actualizar los valores críticos y cambiar el número de intervalos exige adaptar la prueba y las vistas.

Cada escenario reinicia la semilla. Así, las muestras pequeñas son prefijos de las grandes; los cuatro escenarios no son réplicas independientes.

## Modelo pseudoaleatorio: Park–Miller

Monte Carlo es el método de estimación; el generador proporciona sus entradas pseudoaleatorias. Se usa el generador congruencial multiplicativo:

```text
Z(k+1) = (16807 × Z(k)) mod 2147483647
U(k+1) = Z(k+1) / 2147483647
Z(0) = 12345
X(i) = U(2i-1)
Y(i) = U(2i)
```

Los valores U quedan entre 0 y 1, sin incluir los extremos. Con estas constantes, una semilla entera entre 1 y 2147483646 tiene período 2147483646. Java usa `long` para que la multiplicación no se desborde y Python usa enteros de precisión arbitraria. Las divisiones usan doble precisión en ambos lenguajes. No se usan los generadores incorporados de Java y Python porque no garantizan la misma secuencia entre lenguajes.

Comprobación manual del generador con semilla 1: los primeros estados deben ser `16807, 282475249, 1622650073, 984943658, 1144108930`. La semilla 0 es inválida porque dejaría todos los estados en cero. Las constantes del generador están documentadas para este modelo; cambiarlas arbitrariamente puede invalidar sus propiedades y el límite de multiplicación de Java.

## Modelo matemático que comprueba Monte Carlo

Se trabaja en el cuadrado unidad [0,1] × [0,1] y el cuarto de círculo de radio 1. Es equivalente, por simetría, al círculo inscrito de la guía.

```text
Área del cuadrado = 1
Área del cuarto de círculo = π/4
I(i) = 1 si X(i)² + Y(i)² ≤ 1; de lo contrario, 0
Nc = suma de I(i), para i = 1,...,N
π estimado = 4 × Nc/N
Error absoluto = |π estimado - π|
```

La comprobación analítica es:

```text
p = P(X² + Y² ≤ 1) = integral de 0 a 1 de sqrt(1-x²) dx = π/4
Nc ~ Binomial(N, p), bajo el modelo de puntos uniformes independientes
E[π estimado] = π
Var[π estimado] = 16p(1-p)/N
Desviación estándar = 4 × sqrt(p(1-p)/N)
```

Esto explica el orden del error típico, 1/sqrt(N): multiplicar N por 100 reduce la desviación estándar aproximadamente a una décima parte. Es una propiedad estadística bajo el modelo ideal; la secuencia programada es determinista y no prueba independencia. En una ejecución concreta el error puede subir aunque aumente N.

## Chi cuadrado: dos comprobaciones por lenguaje

Se usa el estadístico de Pearson `χ² = suma (O-E)²/E`. Se rechaza H0 si el estadístico supera el valor crítico, con alfa=0,05. Los parámetros teóricos no se estiman de la muestra.

| Prueba | H0 | Frecuencias esperadas | Grados de libertad | Valor crítico |
|---|---|---|---|---|
| Uniformidad de X | X sigue Uniforme(0,1) | N/10 en cada uno de los 10 intervalos | 9 | 16,91897760 |
| Dentro/fuera del círculo | P(dentro)=π/4 | Nπ/4 y N(1-π/4) | 1 | 3,84145882 |

Los intervalos son [0;0,1), [0,1;0,2), ..., [0,9;1). Cada X aporta exactamente una observación. Las frecuencias esperadas son mayores que 5 en los cuatro escenarios. La prueba dentro/fuera usa el valor teórico de π, no el π estimado, para que el contraste tenga sentido.

**Interpretación:** no rechazar H0 significa que esta prueba no encontró evidencia suficiente contra el modelo. No demuestra aleatoriedad ni independencia, y la uniformidad de X no comprueba por sí sola la distribución conjunta de X e Y. Las pruebas entre escenarios y la de círculo pueden estar relacionadas; no son una batería independiente con control global del error. Chi cuadrado contrasta frecuencias; los tiempos se comparan directamente en la tabla, pues no son conteos para esta prueba.

## Archivos de resultados

Cada lenguaje produce `resultados/resumen.csv` (π, error, tiempo y ambos chi cuadrados), `frecuencias.csv` (observado y esperado por intervalo) y `configuracion.csv`.

Las figuras `escenario_N.png` de Java y `escenario_N.png` de Python reúnen cuatro paneles: puntos del cuadrado y círculo, convergencia de π, frecuencias observadas/esperadas de X y cuadro estadístico. Se dibujan hasta 2.000 puntos para evitar saturación visual, pero **los cálculos utilizan todos los puntos**. La convergencia muestra 100 registros acumulados, incluido el último.

`comparativa/` contiene la tabla conjunta `comparacion.csv`, cuatro figuras `comparacion_N.png` y `conclusiones.txt`, generado con los resultados actuales.

## Resultados verificados con semilla 12345

| N | Nc | π estimado (ambos) | Error absoluto | χ² uniformidad | χ² círculo |
|---:|---:|---:|---:|---:|---:|
| 1.000 | 780 | 3,12000000 | 0,02159265 | 8,80000 | 0,17289 |
| 10.000 | 7.816 | 3,12640000 | 0,01519265 | 13,86200 | 0,85590 |
| 100.000 | 78.469 | 3,13876000 | 0,00283265 | 3,90820 | 0,29754 |
| 1.000.000 | 785.280 | 3,14112000 | 0,00047265 | 4,04170 | 0,08284 |

En estos cuatro escenarios no se rechaza ninguna de las dos H0 al 5 %. La mejor aproximación observada corresponde a un millón de puntos. Java fue más rápido en la ejecución de comprobación; consultar los CSV para los tiempos concretos.

Se mide solo el ciclo de generación, conteo y almacenamiento de las muestras visibles y convergencia; se excluyen importaciones, inicio de proceso, construcción inicial de resultados, cálculo final de chi cuadrado, escritura y gráficas. Son mediciones individuales sin calentamiento de la JVM ni réplicas: sirven para esta práctica, pero no permiten concluir un factor de velocidad estable. Para un estudio de rendimiento se necesitarían calentamiento, repeticiones y mediana/variabilidad.

## Verificaciones reproducibles

Desde la raíz, después de ejecutar el proyecto y con el entorno virtual activo. Los comandos son iguales en PowerShell de Windows y Bash de Linux:

```powershell
javac -encoding UTF-8 -cp java/bin -d java/bin java/pruebas/Verificar.java
java -cp java/bin Verificar
python python/verificar.py
python python/comparar.py
```

Las verificaciones revisan una secuencia conocida del generador, un resultado de referencia, suma de frecuencias y convergencia final. La comparación verifica configuración, conteos, frecuencias por intervalo, estimación, error y chi cuadrados entre lenguajes (tolerancia numérica 1e-12); no exige tiempos iguales.

## Respuestas para la defensa

1. **¿Qué es Monte Carlo?** Un método que aproxima cantidades mediante muestreo aleatorio y promedios o proporciones de resultados.
2. **¿Cómo cambia π al aumentar N?** Tiende a estabilizarse alrededor del valor teórico bajo el modelo ideal. En esta ejecución el error disminuyó en los cuatro tamaños, sin que eso sea una garantía general.
3. **¿Qué relación hay entre N y el error?** La desviación estándar disminuye como 1/sqrt(N), mientras el costo de este ciclo crece aproximadamente en proporción a N. Una precisión diez veces mayor suele requerir unas cien veces más puntos.
4. **¿Cuál fue la mejor aproximación?** Para esta semilla, N=1.000.000 dio 3,14112, con error aproximado de 0,00047265.
5. **¿Qué diferencias se observaron entre lenguajes?** Los resultados numéricos coincidieron y los tiempos difirieron. Java tuvo menor tiempo en la comprobación local; influyen la JVM, el intérprete, el equipo y la carga del sistema.
6. **¿Por qué podrían diferir los resultados?** Por semillas, generadores, orden de consumo, precisión o criterios geométricos diferentes. Aquí se fijan los mismos parámetros y el mismo orden para reproducir la secuencia.
7. **¿Por qué importa el generador?** Un muestreo sesgado o con dependencias puede distorsionar la estimación; una semilla fija permite repetir y revisar el experimento. Chi cuadrado es una comprobación parcial.
8. **¿Más puntos garantizan menos error en cada ejecución?** No. La variación aleatoria puede alejar temporalmente la estimación; la reducción del error se entiende estadísticamente.
9. **¿Dónde se aplica?** En ingeniería para confiabilidad y tolerancias; economía para escenarios de riesgo; informática para algoritmos probabilísticos; ciencias para integración y propagación de incertidumbre.
