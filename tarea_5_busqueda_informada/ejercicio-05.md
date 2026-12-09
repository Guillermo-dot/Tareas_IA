# Ejercicio 5 — Comparar Greedy y A*

> Los resultados se obtuvieron ejecutando los programas del repositorio. Las evidencias están incluidas como imágenes PNG.

## Pareja elegida

Usé Oradea como origen y Bucharest como destino. Los dos programas usaron la estimación de distancia en línea recta hacia Bucharest que trae el proyecto.

## Resultados

| Método | Ruta | Carreteras | Km | Nodos expandidos |
|---|---|---:|---:|---:|
| Greedy | Oradea → Sibiu → Fagaras → Bucharest | 3 | 461 | 3 |
| A* | Oradea → Sibiu → Rimnicu Vilcea → Pitesti → Bucharest | 4 | 429 | 6 |

Heurística usada por los dos: distancia en línea recta estimada hacia Bucharest.

## Diagrama del subgrafo y estimaciones

El dibujo reúne las carreteras usadas por Greedy y A*. Los valores de `h` son la distancia estimada en línea recta hasta Bucharest.

![Diagrama del subgrafo de búsqueda informada](evidencias/01_diagrama_subgrafo.png)

| Ciudad | h hacia Bucharest |
|---|---:|
| Oradea | 380 km |
| Zerind | 374 km |
| Sibiu | 253 km |
| Fagaras | 176 km |
| Rimnicu Vilcea | 193 km |
| Pitesti | 100 km |
| Bucharest | 0 km |

## Lo que observé

Greedy expandió la menor cantidad de nodos posible (solo 3) y llegó en menos carreteras, pero no encontró la ruta más corta en kilómetros. Al llegar a Sibiu, prefirió ir directo hacia Fagaras porque su distancia estimada a Bucharest era menor que la de Rimnicu Vilcea (176 km frente a 193 km), sin importar que el tramo entre Fagaras y Bucharest sea muy largo (211 km).

Por otro lado, A* evalúa tanto el costo real acumulado ($g$) como la estimación ($h$). Desde Sibiu calcula que ir por Fagaras tiene un costo estimado de 426 km (250 + 176), mientras que por Rimnicu Vilcea es de 424 km (231 + 193). Al explorar esa rama, termina encontrando el camino por Pitesti, que aunque tiene una carretera más, ahorra 32 km en total (429 km frente a 461 km).

## Rutas obtenidas

Greedy: Oradea → Sibiu → Fagaras → Bucharest

A*: Oradea → Sibiu → Rimnicu Vilcea → Pitesti → Bucharest

## Evidencia de ejecución

Las siguientes imágenes muestran el listado de heurísticas y las salidas completas de Greedy y A*.

### Heurística hacia Bucharest

![Listado de heurísticas](evidencias/02_heuristicas.png)

### Greedy

![Ejecución de Greedy](evidencias/03_greedy.png)

### A*

![Ejecución de A estrella](evidencias/04_a_estrella.png)