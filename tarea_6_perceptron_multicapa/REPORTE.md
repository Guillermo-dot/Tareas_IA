# Ejercicio 6 — Comparación de MLP en Iris

## Ejecución y alcance de la evidencia

Las dos copias de notebook se ejecutaron localmente, de principio a fin, con TensorFlow/Keras en un entorno virtual Python 3.12. Las celdas de entrenamiento, resúmenes y figuras contienen outputs de esa ejecución local; no se presentan outputs antiguos/cacheados como resultados nuevos. Los archivos PNG listados abajo también se exportaron durante esas corridas. No se ejecutó en Google Colab: la ejecución y las capturas de Colab requeridas por el enunciado siguen pendientes.

| Implementación | Topología | Épocas | Métrica final local |
|---|---:|---:|---:|
| NumPy manual | 4×3×3 | 500 | Error = **0.0607048270** |
| NumPy manual | 4×3×3×3×3 | 500 | Error = **0.1008582348** |
| Keras/TensorFlow | 4×3×3 | 500 | MSE loss = **0.1851362586** |
| Keras/TensorFlow | 4×3×3×3×3 | 500 | MSE loss = **0.2222219110** |

Las cuatro cifras son los valores finales reportados por sus respectivos entrenamientos, no resultados previos. La curva NumPy original usa el cálculo que trae el notebook (`suma del error de las 3 salidas / N`), mientras que `MeanSquaredError` de Keras promedia también las salidas; por ello no se comparan directamente los valores absolutos entre frameworks. Dentro de cada implementación, la corrida profunda terminó con mayor error/pérdida que la original. No se cambió la topología junto con tasa, épocas o función de activación: las corridas usaron sigmoide, MSE, SGD η=0.03 y 500 épocas.

En este experimento la red profunda no mejora el resultado. Esto es compatible con una tarea Iris pequeña y con la atenuación de gradientes que puede producir apilar sigmoides; la inicialización y el algoritmo de actualización de NumPy y Keras también difieren, por lo que sus curvas no tienen por qué coincidir.

## Archivos y evidencias

- `04 Multilayer perceptron.ipynb`: notebook manual copiado; conserva la corrida 4×3×3 y añade forward/backprop completa para 4×3×3×3×3. Las deltas ocultas recorren de salida hacia entrada y usan la capa siguiente.
- `05 Keras - multilayer perceptron - iris.ipynb`: copia con corrida 4×3×3 conservada y corrida profunda agregada con cuatro `Dense(3, activation="sigmoid")`. Incluye resumen del modelo profundo (4 capas Dense), predicción de ejemplo y gráficos.
- `numpy_original.png`, `numpy_profunda.png`, `keras_original.png`, `keras_profunda.png`: curvas exportadas por las celdas locales de cada notebook.

Outputs y PNG son evidencia **local**, no capturas de Colab. Las notebooks originales del repositorio no se modificaron.

## Reproducibilidad local

Desde esta carpeta, crear un entorno con Python 3.12 e instalar dependencias (TensorFlow no estaba instalado en el Python 3.13 principal; se instaló en un venv temporal local):

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install tensorflow scikit-learn matplotlib pandas nbformat nbclient ipykernel
```

Abrir ambas notebooks en Jupyter con ese kernel y ejecutar todas las celdas en orden. Alternativamente, con `nbclient` instalado:

```bash
jupyter nbconvert --to notebook --execute "04 Multilayer perceptron.ipynb" --inplace
jupyter nbconvert --to notebook --execute "05 Keras - multilayer perceptron - iris.ipynb" --inplace
```

Las semillas son 2026 para la corrida original y 2027 para la profunda. TensorFlow/Keras se ejecutó realmente en el entorno virtual usado para estas evidencias. **Pendiente de entrega:** repetir/verificar ambas notebooks en Colab y agregar las capturas de sus cuatro curvas, los dos `model.summary()` de Keras y el entorno/menú Runtime de Colab.

## Verificación posterior en Google Colab

Se ejecutaron ambas topologías de [NumPy](https://colab.research.google.com/drive/1S99wgcNq2oHk7lQQLdyR-IFclaNq9meP) y [Keras](https://colab.research.google.com/drive/1_qlqpjsMa6keEv3cWvkO1sjTnWsX8ULJ) con CPU. Los notebooks exportados contienen las curvas y, en Keras, los resúmenes del modelo. Las figuras exportadas se guardan en `evidencias-colab/`.

| Implementación | Error o pérdida original | Error o pérdida profunda |
|---|---:|---:|
| NumPy | 0.0607048270 | 0.1008582348 |
| Keras | 0.1847896874 | 0.2221785784 |

En ambas implementaciones la red profunda termina con mayor error o pérdida que la original en estas corridas.
