## Consulta — AccesoNoche(Ana)
### Forward chaining
Hechos iniciales: Estudiante(Ana), Estudiante(Luis), Profesor(Marta), TieneCredencial(Ana), TieneCredencial(Marta), HorarioNocturno(Hoy)
Consulta: AccesoNoche(Ana)
-- Ronda 1; base al inicio: Estudiante(Ana), Estudiante(Luis), Profesor(Marta), TieneCredencial(Ana), TieneCredencial(Marta), HorarioNocturno(Hoy)
Dispara R_miembro_est con {'x_1': 'Ana'}: Miembro(Ana)
Dispara R_miembro_prof con {'x_2': 'Marta'}: Miembro(Marta)
Dispara R_beca con {'x_4': 'Ana'}: Becario(Ana)
-- Ronda 2; base al inicio: Estudiante(Ana), Estudiante(Luis), Profesor(Marta), TieneCredencial(Ana), TieneCredencial(Marta), HorarioNocturno(Hoy), Miembro(Ana), Miembro(Marta), Becario(Ana)
Dispara R_acceso con {'x_7': 'Ana'}: AccesoNoche(Ana)
Dispara R_acceso con {'x_7': 'Marta'}: AccesoNoche(Marta)
-- Ronda 3; base al inicio: Estudiante(Ana), Estudiante(Luis), Profesor(Marta), TieneCredencial(Ana), TieneCredencial(Marta), HorarioNocturno(Hoy), Miembro(Ana), Miembro(Marta), Becario(Ana), AccesoNoche(Ana), AccesoNoche(Marta)
Punto fijo: no hay hechos nuevos.
Resultado: SÍ
Átomos nuevos (orden): Miembro(Ana), Miembro(Marta), Becario(Ana), AccesoNoche(Ana), AccesoNoche(Marta)
### Backward chaining
Consulta: AccesoNoche(Ana)
Meta: AccesoNoche(Ana)
Prueba R_acceso: AccesoNoche(x_3)
  Meta: Miembro(Ana)
  Prueba R_miembro_est: Miembro(x_4)
    Meta: Estudiante(Ana)
    Hecho: Estudiante(Ana)
    Meta: TieneCredencial(Ana)
    Hecho: TieneCredencial(Ana)
  Meta: HorarioNocturno(Hoy)
  Hecho: HorarioNocturno(Hoy)
Resultado: SÍ

## Consulta — AccesoNoche(Luis)
### Forward chaining
Hechos iniciales: Estudiante(Ana), Estudiante(Luis), Profesor(Marta), TieneCredencial(Ana), TieneCredencial(Marta), HorarioNocturno(Hoy)
Consulta: AccesoNoche(Luis)
-- Ronda 1; base al inicio: Estudiante(Ana), Estudiante(Luis), Profesor(Marta), TieneCredencial(Ana), TieneCredencial(Marta), HorarioNocturno(Hoy)
Dispara R_miembro_est con {'x_1': 'Ana'}: Miembro(Ana)
Dispara R_miembro_prof con {'x_2': 'Marta'}: Miembro(Marta)
Dispara R_beca con {'x_4': 'Ana'}: Becario(Ana)
-- Ronda 2; base al inicio: Estudiante(Ana), Estudiante(Luis), Profesor(Marta), TieneCredencial(Ana), TieneCredencial(Marta), HorarioNocturno(Hoy), Miembro(Ana), Miembro(Marta), Becario(Ana)
Dispara R_acceso con {'x_7': 'Ana'}: AccesoNoche(Ana)
Dispara R_acceso con {'x_7': 'Marta'}: AccesoNoche(Marta)
-- Ronda 3; base al inicio: Estudiante(Ana), Estudiante(Luis), Profesor(Marta), TieneCredencial(Ana), TieneCredencial(Marta), HorarioNocturno(Hoy), Miembro(Ana), Miembro(Marta), Becario(Ana), AccesoNoche(Ana), AccesoNoche(Marta)
Punto fijo: no hay hechos nuevos.
Resultado: NO
Átomos nuevos (orden): Miembro(Ana), Miembro(Marta), Becario(Ana), AccesoNoche(Ana), AccesoNoche(Marta)
### Backward chaining
Consulta: AccesoNoche(Luis)
Meta: AccesoNoche(Luis)
Prueba R_acceso: AccesoNoche(x_3)
  Meta: Miembro(Luis)
  Prueba R_miembro_est: Miembro(x_4)
    Meta: Estudiante(Luis)
    Hecho: Estudiante(Luis)
    Meta: TieneCredencial(Luis)
    Falla meta: TieneCredencial(Luis)
  Falla R_miembro_est
  Prueba R_miembro_prof: Miembro(x_9)
    Meta: Profesor(Luis)
    Falla meta: Profesor(Luis)
  Falla R_miembro_prof
  Falla meta: Miembro(Luis)
Falla R_acceso
Falla meta: AccesoNoche(Luis)
Resultado: NO

## Consulta — AccesoNoche(Marta)
### Forward chaining
Hechos iniciales: Estudiante(Ana), Estudiante(Luis), Profesor(Marta), TieneCredencial(Ana), TieneCredencial(Marta), HorarioNocturno(Hoy)
Consulta: AccesoNoche(Marta)
-- Ronda 1; base al inicio: Estudiante(Ana), Estudiante(Luis), Profesor(Marta), TieneCredencial(Ana), TieneCredencial(Marta), HorarioNocturno(Hoy)
Dispara R_miembro_est con {'x_1': 'Ana'}: Miembro(Ana)
Dispara R_miembro_prof con {'x_2': 'Marta'}: Miembro(Marta)
Dispara R_beca con {'x_4': 'Ana'}: Becario(Ana)
-- Ronda 2; base al inicio: Estudiante(Ana), Estudiante(Luis), Profesor(Marta), TieneCredencial(Ana), TieneCredencial(Marta), HorarioNocturno(Hoy), Miembro(Ana), Miembro(Marta), Becario(Ana)
Dispara R_acceso con {'x_7': 'Ana'}: AccesoNoche(Ana)
Dispara R_acceso con {'x_7': 'Marta'}: AccesoNoche(Marta)
-- Ronda 3; base al inicio: Estudiante(Ana), Estudiante(Luis), Profesor(Marta), TieneCredencial(Ana), TieneCredencial(Marta), HorarioNocturno(Hoy), Miembro(Ana), Miembro(Marta), Becario(Ana), AccesoNoche(Ana), AccesoNoche(Marta)
Punto fijo: no hay hechos nuevos.
Resultado: SÍ
Átomos nuevos (orden): Miembro(Ana), Miembro(Marta), Becario(Ana), AccesoNoche(Ana), AccesoNoche(Marta)
### Backward chaining
Consulta: AccesoNoche(Marta)
Meta: AccesoNoche(Marta)
Prueba R_acceso: AccesoNoche(x_3)
  Meta: Miembro(Marta)
  Prueba R_miembro_est: Miembro(x_4)
    Meta: Estudiante(Marta)
    Falla meta: Estudiante(Marta)
  Falla R_miembro_est
  Prueba R_miembro_prof: Miembro(x_9)
    Meta: Profesor(Marta)
    Hecho: Profesor(Marta)
  Meta: HorarioNocturno(Hoy)
  Hecho: HorarioNocturno(Hoy)
Resultado: SÍ
