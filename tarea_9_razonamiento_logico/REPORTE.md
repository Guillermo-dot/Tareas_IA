# Ejercicio 9 — Encadenamiento en la biblioteca

## Resultados comprobados

Se implementaron ambos algoritmos sobre `kb.yaml`. En las tres consultas de la base original, FC deriva hasta punto fijo y, en todas, produce en este orden: `Miembro(Ana)`, `Miembro(Marta)`, `Becario(Ana)`, `AccesoNoche(Ana)`, `AccesoNoche(Marta)`. Por ello `AccesoNoche(Ana)` y `AccesoNoche(Marta)` dan **SÍ** y `AccesoNoche(Luis)` da **NO**. No aparecen para Luis `Miembro`, `Becario` ni `AccesoNoche`.

BC dio **SÍ** para Ana usando `R_acceso` y `R_miembro_est`, con los hechos Estudiante(Ana), TieneCredencial(Ana) y HorarioNocturno(Hoy); su traza no recorre a Luis, Marta, `R_beca` ni Becario. Para Marta primero intenta `R_miembro_est` y falla en Estudiante(Marta), luego usa `R_miembro_prof` y Profesor(Marta), y finalmente satisface HorarioNocturno(Hoy): **SÍ**. Para Luis falla TieneCredencial(Luis) bajo la regla de estudiante y Profesor(Luis) bajo la regla de profesor: **NO**. Las seis ejecuciones y sus trazas completas están en `trazas_consultas.md`.

`Becario(Ana)` aparece en FC porque este algoritmo aplica toda regla cuyas premisas se cumplen, sin importar la consulta. BC solo abre reglas relevantes para la meta: Becario no es requisito para AccesoNoche. Al buscar Miembro(Marta), BC prueba primero la regla estudiantil porque conserva el orden de reglas especificado; solo tras fallar pasa a la regla de profesor.

## Corrida adicional y validaciones

En una corrida separada se añadió `TieneCredencial(Luis)`. FC derivó en orden `Miembro(Ana)`, `Miembro(Luis)`, `Miembro(Marta)`, `Becario(Ana)`, `Becario(Luis)`, `AccesoNoche(Ana)`, `AccesoNoche(Luis)`, `AccesoNoche(Marta)`. La consulta de Luis quedó probada por ambos métodos. Evidencia completa: `traza_luis_credencial.md`. `test_razonamiento.py` comprueba orden/cierre de FC, resultados, camino de BC, caso adicional y que la detección de una regla cíclica corte la recursión.
