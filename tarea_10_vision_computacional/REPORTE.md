# Ejercicio 10 — Predicciones con YOLOv8n

Se ejecutó el [notebook en Colab](https://colab.research.google.com/drive/1lDLmCJMoYOw6Deq-gWYTkyJ2NIaF06Sv) con una Tesla T4. El log confirma tres épocas con `coco128.yaml`. La copia exportada contiene los resultados y las cuatro imágenes anotadas están en `evidencias-colab/`.

| Imagen | Método | Detecciones | Cajas |
|---|---|---|---|
| Zidane | CLI | 2 personas, 1 corbata | 3 |
| Bus | Python, tras el entrenamiento | 4 personas, 1 autobús | 5 |
| Eileen Collins | CLI | 1 persona | 1 |
| Eileen Collins | Python, tras el entrenamiento | 1 persona | 1 |

La foto alternativa muestra el traje y la bandera, pero la salida solo etiqueta a la persona. El traje espacial y la bandera no son categorías específicas del conjunto COCO. CLI y Python coinciden en la clase y el número de cajas para la foto alternativa. Las dos llamadas usan la misma imagen. El CLI usa los pesos preentrenados y Python reutiliza el modelo después de entrenarlo, así que la coincidencia se refiere a las detecciones observadas, sin asumir coordenadas o confianzas idénticas.

Como no había una foto del estudiante, se usó la [fotografía pública de Eileen Collins distribuida por scikit-image](https://raw.githubusercontent.com/scikit-image/scikit-image/v0.25.2/skimage/data/astronaut.png). Si el profesor exige autoría propia, queda pendiente repetir las dos predicciones con una foto del estudiante.
