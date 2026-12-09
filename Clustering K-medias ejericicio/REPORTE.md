# Ejercicio 7 — Separar los blobs y volver a elegir k

## Estado de la entrega

Se reprodujeron localmente los dos escenarios con scikit-learn 1.6.1, conservando `n_samples=2000`, `random_state=7`, `KMeans(random_state=42)` y el barrido de k=1…9. El notebook original del repositorio y su carpeta `project/` no se modificaron. **La ejecución en Google Colab, el notebook guardado en Colab y la captura del entorno Colab están pendientes**: esta sesión no tiene autorización/acceso de usuario a su Drive o runtime, así que no se afirma falsamente que hubo ejecución allí. Las ocho imágenes incluidas son evidencia local real, no capturas de Colab.

## Parámetros del experimento

- Original: centros `[[0.2,2.3],[-1.5,2.3],[-2.8,1.8],[-2.8,2.8],[-2.8,1.3]]`; std `[0.4,0.3,0.1,0.1,0.1]`.
- Modificado: centros `[[-6,0],[-3,5],[0,0],[3,5],[6,0]]`; std `[0.45,0.45,0.45,0.45,0.45]`.
- Se mantuvieron cinco centros y los mismos 2000 puntos reproducibles; solo se cambiaron centros y desviaciones.

## Resultados numéricos locales

| Datos | Inercia k=3 | Inercia k=5 | Inercia k=8 | k de mayor silueta | Silueta k=4 | Silueta k=5 |
|---|---:|---:|---:|---:|---:|---:|
| Originales | 653.217 | 224.074 | 127.131 | 4 (0.6885) | 0.6885 | 0.6268 |
| Modificados | 14262.409 | 792.437 | 651.191 | 5 (0.8582) | 0.6891 | 0.8582 |

Los datos originales hacen que tres nubes de la izquierda se mezclen/parezcan una sola, por eso el codo favorece cuatro grupos pese a haberse generado cinco; la silueta también alcanza su máximo en k=4. Al separar ampliamente los centros, el codo cambia marcadamente entre k=4 y k=5, y la silueta máxima se desplaza a k=5. La inercia sigue disminuyendo para k mayores (por ejemplo, k=8), por lo que no se elige el mínimo absoluto.

## Evidencias

En `evidencias/` hay scatter, Voronoi k=5, codo y silueta para cada versión, más `metricas.csv`. Las capturas exigidas de Colab y la entrega/subida de la copia permanecen pendientes hasta ejecutar allí siguiendo `INSTRUCCIONES.md`.

## Verificación posterior en Google Colab

El [notebook comparativo ejecutado en Colab](https://colab.research.google.com/drive/1ffRLgW7sEXG7dHmhcmlQPA5iLShEr11O) produjo ocho figuras, extraídas también en `evidencias-colab/`. La silueta máxima de los centros originales fue 0.6885 en k=4. Con los centros separados subió a 0.8582 en k=5.
