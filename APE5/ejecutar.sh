#!/bin/bash
# Ejecuta la práctica: primero Python y luego Java.
cd "$(dirname "$0")"

echo ">>> PYTHON"
if [ ! -d python/.venv ]; then
    python3 -m venv python/.venv
    python/.venv/bin/pip install -q -r python/requirements.txt
fi
python/.venv/bin/python python/main.py

echo
echo ">>> JAVA"
mkdir -p java/out
javac -encoding UTF-8 -d java/out $(find java/src -name "*.java")
java -cp java/out Main
