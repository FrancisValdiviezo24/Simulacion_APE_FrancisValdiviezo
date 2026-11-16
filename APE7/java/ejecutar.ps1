$ErrorActionPreference = 'Stop'
Push-Location $PSScriptRoot
try {
    New-Item -ItemType Directory -Force bin | Out-Null
    javac -encoding UTF-8 -d bin src/Main.java src/modelo/Generador.java src/modelo/Resultado.java src/controlador/ControladorSimulacion.java src/vista/VistaConsola.java
    if ($LASTEXITCODE -ne 0) { throw 'Error al compilar Java.' }
    java -cp bin Main
    if ($LASTEXITCODE -ne 0) { throw 'Error al ejecutar Java.' }
} finally { Pop-Location }
