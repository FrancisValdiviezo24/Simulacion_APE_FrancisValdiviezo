# APE10 · Simulación de distribuciones de probabilidad

Este programa genera muestras de nueve distribuciones de probabilidad y compara los resultados de la simulación con los valores teóricos. Al ejecutarlo, se muestra una tabla en la terminal y se abre una gráfica por distribución.

## Requisitos

- Python 3.10 o posterior.
- Acceso a internet para instalar las dependencias de [requirements.txt](requirements.txt).
- Un entorno de escritorio para visualizar las gráficas en ventanas.

Ejecuta los comandos desde la carpeta `APE10`, donde se encuentran `Main.py` y `requirements.txt`. El nombre `Main.py` lleva mayúscula inicial, algo importante en Linux.

## Instalación y ejecución en Linux

Abre una terminal dentro de `APE10` y ejecuta:

```bash
python3 --version
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python Main.py
```

En Ubuntu o Debian, si la creación del entorno virtual indica que falta `venv` o `ensurepip`, instala el paquete `python3-venv` con `sudo apt install python3-venv` y vuelve a ejecutar la creación del entorno.

## Instalación y ejecución en Windows

Abre PowerShell dentro de `APE10` y ejecuta:

```powershell
py -3 --version
py -3 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe Main.py
```

Si PowerShell no reconoce `py` pero sí `python`, usa `python --version` y `python -m venv .venv` en los dos primeros pasos.

Los comandos usan directamente el Python del entorno virtual. Para volver a ejecutar el programa después de instalar las dependencias, basta con repetir la última línea de tu sistema operativo.

## Parámetros de la simulación

La configuración está en [Model/Escenario/escenario.py](Model/Escenario/escenario.py). Por defecto se generan **10 000 datos por distribución**. El controlador parte de la semilla **42** y suma uno para cada distribución en el orden de la tabla. Para repetir una ejecución, conserva el tamaño de muestra, las semillas, el orden y las versiones de las dependencias.

| Distribución | Semilla | Parámetros | Descripción |
| --- | ---: | --- | --- |
| Uniforme | 42 | Límite inferior = 0, límite superior = 10 | Definen el intervalo en el que se reparten los valores de manera uniforme. |
| Beta | 43 | α = 2, β = 5 | Determinan la forma de la curva entre 0 y 1. Con estos valores hay más datos hacia la parte baja del intervalo. |
| Erlang | 44 | k = 3, λ = 0,5 | k es el número de etapas y λ es la tasa de cada etapa. La distribución describe el tiempo total de las tres etapas. |
| Triangular | 45 | a = 2, c = 5, b = 10 | a es el mínimo, c es la moda y b es el máximo. |
| Exponencial | 46 | λ = 0,5 | λ es la tasa. El tiempo promedio de espera es 1/λ, que en este caso equivale a 2 unidades. |
| Gamma | 47 | k = 2,5, λ = 0,5 | k determina la forma de la curva y λ es la tasa. |
| Poisson | 48 | λ = 4 | λ es el número promedio de eventos por intervalo. |
| Johnson SB | 49 | a = 0,5, b = 1 | Controlan la forma de la distribución entre 0 y 1. a influye en la asimetría y b en la dispersión. |
| Normal | 50 | μ = 10, σ = 1 | μ es la media y σ es la desviación estándar. |

## Cómo funciona el programa

1. [Main.py](Main.py) carga el escenario y prepara el controlador, el generador y las vistas.
2. El [controlador](Controller/controller.py) usa la [fábrica](Factory/distribution_factory.py) para crear cada distribución con sus parámetros.
3. El [generador](Service/T_inverse_generator.py) produce números aleatorios uniformes con la semilla asignada y llama a la transformación implementada por cada distribución.
4. El [servicio de estadísticas](Service/statistics_service.py) calcula la media, la varianza muestral y la desviación estándar, y compara los resultados con sus valores teóricos.
5. Las vistas presentan la [tabla en la terminal](Views/console_view.py) y las [gráficas](Views/graphics_view.py).

## Cómo leer los resultados

En la terminal, la tabla muestra la media, la varianza y la desviación estándar, tanto teóricas como experimentales. Las últimas columnas indican el error porcentual de la media y de la varianza.

En cada gráfica, las barras muestran cómo se reparten los datos simulados y la línea roja representa la distribución teórica. En Poisson se usan puntos para marcar la probabilidad de cada valor entero. La línea azul discontinua marca la media experimental y la línea verde punteada marca la media teórica.

Como referencia, con la configuración incluida la distribución normal obtuvo una media experimental de **9,9992** frente a **10,0000** y Poisson obtuvo **4,0239** frente a **4,0000**.

## Problemas comunes

- **No se encuentra `Main.py` o `requirements.txt`.** Comprueba que la terminal esté abierta en `APE10` y que hayas escrito el nombre con la mayúscula inicial.
- **Aparece `ModuleNotFoundError`.** Instala las dependencias con el Python del entorno virtual y usa ese mismo ejecutable para iniciar el programa.
- **La tabla aparece, pero las gráficas no se abren.** Comprueba que estés ejecutando el programa en una sesión con entorno gráfico. Las ventanas permanecen abiertas hasta que las cierres.
