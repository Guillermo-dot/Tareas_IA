# Ejercicio 9 — Encadenamiento en la biblioteca

## Ejecución

Desde esta carpeta:

```bash
python3 -m pip install -r requirements.txt
python3 razonamiento.py --output trazas_consultas.md
python3 razonamiento.py --query 'AccesoNoche(Luis)' --add-fact 'TieneCredencial(Luis)' --output traza_luis_credencial.md
python3 -m unittest -v
```

`kb.yaml` es la base original (sin hechos adicionales); los hechos y las reglas conservan el orden del enunciado. El argumento `--add-fact` solo afecta esa ejecución. El programa recorre FC hasta punto fijo, y BC prueba los hechos primero y las reglas en orden, cortando metas repetidas en la pila. Las trazas generadas se guardan en los archivos indicados.
