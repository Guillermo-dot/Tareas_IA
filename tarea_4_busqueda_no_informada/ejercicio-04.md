# Ejercicio 2 — Comparar búsquedas no informadas

> Los resultados se obtuvieron ejecutando los programas del repositorio. Las evidencias están incluidas como imágenes PNG.

## Pareja elegida

Usé Lugoj como origen y Urziceni como destino. Es una pareja distinta de Arad a Bucharest, que es el ejemplo que viene por defecto, y permite observar rutas que atraviesan la zona sur y centro del mapa.

## Resultados

| Método | Ruta | Carreteras | Km | Nodos expandidos | Estado |
|---|---|---:|---:|---:|---|
| BFS | Lugoj → Mehadia → Drobeta → Craiova → Pitesti → Bucharest → Urziceni | 6 | 594 | 15 | Solución |
| UCS | Lugoj → Mehadia → Drobeta → Craiova → Pitesti → Bucharest → Urziceni | 6 | 594 | 17 | Solución |
| DFS | Lugoj → Timisoara → Arad → Sibiu → Fagaras → Bucharest → Urziceni | 6 | 686 | 6 | Solución |
| DLS, límite 3 | No llegó a Urziceni | — | — | 5 | Cutoff |
| DLS, límite 6 | Lugoj → Timisoara → Arad → Sibiu → Fagaras → Bucharest → Urziceni | 6 | 686 | 8 | Solución |
| IDS, último límite 6 | Lugoj → Mehadia → Drobeta → Craiova → Pitesti → Bucharest → Urziceni | 6 | 594 | 31 | Solución |

## Diagrama del subgrafo usado

Las carreteras son de ida y vuelta. El dibujo reúne los caminos que aparecieron en los resultados de los algoritmos.

![Diagrama del subgrafo de búsqueda no informada](evidencias/01_diagrama_subgrafo.png)

## Lo que observé

En este caso, tanto BFS como UCS encontraron exactamente la misma ruta, pero por razones diferentes: BFS buscó la menor cantidad de carreteras (6 saltos) y UCS encontró la menor distancia total (594 km), coincidiendo ambos caminos hacia el sur.

DFS también encontró una ruta de 6 carreteras, pero tomando el desvío por el norte hacia Timisoara y Arad, lo que resultó en una distancia mayor (686 km) aunque expandió muchos menos nodos. DLS con límite 3 se detuvo antes de alcanzar el objetivo, mientras que con límite 6 logró completarlo. Por su parte, IDS fue incrementando la profundidad paso a paso hasta hallar la misma solución óptima en saltos que BFS.

## Ruta de seis carreteras (menor distancia)

Lugoj → Mehadia → Drobeta → Craiova → Pitesti → Bucharest → Urziceni

## Evidencia de ejecución

Las siguientes imágenes muestran las salidas completas obtenidas al ejecutar cada programa.

### BFS

![Ejecución de BFS](evidencias/02_bfs.png)

### UCS

![Ejecución de UCS](evidencias/03_ucs.png)

### DFS

![Ejecución de DFS](evidencias/04_dfs.png)

### DLS con límite 3

![Ejecución de DLS con límite 3](evidencias/05_dls_limite_3.png)

### DLS con límite 6

![Ejecución de DLS con límite 6](evidencias/06_dls_limite_6.png)

### IDS

![Ejecución de IDS](evidencias/07_ids.png)