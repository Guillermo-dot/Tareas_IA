# Ejercicio 8 — Cliff Walking con Q-learning

Implementación tabular propia del entorno del libro (4×12), sin Gym ni dependencias externas. Parámetros: α=0.5, γ=1, ε=0.1, 500 episodios, máximo 200 pasos por episodio, Q inicializada en cero y semilla 42. Acciones y desempate greedy fijos: N, E, S, W. La exploración elige uniformemente entre las cuatro acciones.

## Resultado

La evaluación greedy tras entrenar recorre S→(2,0)→(2,1)→…→(2,11)→G: **13 pasos, retorno −13**. Política de la cuadrícula, en `cliff_walking.py` al ejecutar el programa; los estados del acantilado están marcados C. Datos de todos los episodios en `episode_returns.csv` y curva de media móvil de 10 episodios en `episode_returns.svg`.

Métricas obtenidas con semilla 42: primer retorno −254, último −13, media −53.420, mínimo −992 y máximo −13. La curva de entrenamiento incluye exploración ε=0.1 y no representa la evaluación greedy; una acción aleatoria hacia el acantilado puede incurrir −100, así que el retorno de entrenamiento queda por debajo de −13.

El trayecto óptimo sube una casilla y avanza once columnas por la fila contigua al precipicio antes de bajar a G. Son 13 transiciones, cada una con −1. Cualquier desvío no acantilado necesita más pasos; una caída suma −100, por lo que no mejora el retorno. En una caída, el sucesor `s'` del backup es **S=(3,0)**, no el acantilado: se devuelve al inicio y el episodio continúa. Por eso el blanco usa `−100 + γ max_a Q(S,a)` y no se anula el término futuro como en una transición terminal. El único estado terminal es G.

## Reproducción y pruebas

Desde este directorio:

```bash
python3 cliff_walking.py
python3 -m unittest -v
```

Pruebas cubren norte desde S, caída/reinicio no terminal, entrada a G, choque con borde y resultado greedy aprendido.
