# Examen Práctico - Unidad 2: Frontend SPA (Vuelos)

**Asignatura:** Lenguaje de Programación II
**Docente:** Ing. Bonnier Nilss Mamani Larico
**Duración:** 1h 30min (desarrollo) + revisión
**Nota máxima:** 15 puntos (10 implementación + 5 oral)

---

## Consigna

Crear un proyecto Angular con 2 rutas:

1. **Reserva de vuelo**: flujo completo de selección de vuelo, cotización, registro de pasajeros y equipaje, y visualización de la boleta.
2. **Búsqueda de reserva**: consulta de una reserva existente por documento de pasajero y número de vuelo.

Backend ya desplegado (API DRF documentada en `README.md`).

---

## Parte 1: Implementación (10 puntos)

Evaluación todo o nada por ítem: **1 punto si el objetivo está logrado, 0 si no.**

### Ruta 1 - Proceso de reserva

| N° | Criterio | Punto |
|----|----------|-------|
| 1 | Listado de vuelos consumido desde `GET /api/vuelos/` | 1 |
| 2 | Listado ordenable mediante `?order=numero` y `?order=fecha` | 1 |
| 3 | Paso 1: selección de vuelo + ingreso de cantidad de pasajeros | 1 |
| 4 | Cotización en vivo: cálculo del total estimado en el frontend | 1 |
| 5 | Paso 2: formulario dinámico con N bloques de pasajeros (según cantidad indicada) | 1 |
| 6 | Cada pasajero permite agregar equipaje desde `GET /api/equipajes/` | 1 |
| 7 | Envío correcto de `POST /api/reservas/` con payload anidado (vuelo + pasajeros + equipaje) | 1 |
| 8 | Visualización de la boleta de respuesta (total oficial calculado por el backend) | 1 |

### Ruta 2 - Búsqueda de reserva

| N° | Criterio | Punto |
|----|----------|-------|
| 9 | Formulario de búsqueda (documento + número de vuelo) consume `GET /api/reservas/buscar/` | 1 |
| 10 | Manejo correcto del caso "no encontrado" (404) mostrando mensaje al usuario, y en caso de encontrarla, mostrar la fecha del vuelo resaltada con una alerta visual indicando cuántos días faltan para volar | 1 |

**Subtotal implementación: ____ / 10**

---

## Parte 2: Sustentación oral (5 puntos)

5 preguntas formuladas por el docente sobre la implementación realizada. Cada pregunta vale 1 punto.

Las preguntas:
- Se basan en lo que el estudiante implementó (señalando pantalla/código propio)
- Verifican comprensión del flujo de datos, no memorización de sintaxis
- Pueden incluir escenarios tipo "¿qué pasaría si...?"

| N° | Resultado | Punto |
|----|-----------|-------|
| 1 | | |
| 2 | | |
| 3 | | |
| 4 | | |
| 5 | | |

**Subtotal oral: ____ / 5**

---

## Nota final

**Implementación (____ /10) + Oral (____ /5) = ____ / 15**

---

## Observaciones