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

| N° | Criterio | Lo que debe mostrar | Punto |
|----|----------|----------------------|-------|
| 1 | Listado de vuelos consumido desde `GET /api/vuelos/` | Una vista/componente que liste los 30 vuelos disponibles, mostrando al menos: número de vuelo, origen, destino, fecha y hora de salida, fecha y hora de llegada, y precio. Los datos deben venir realmente del backend (no hardcodeados). | 1 |
| 2 | Listado ordenable mediante `?order=numero` y `?order=fecha` | Un control en la interfaz (botones, select o columnas clicables) que permita cambiar el orden del listado, disparando la petición con `?order=numero` o `?order=fecha` y reflejando el cambio en la lista mostrada. | 1 |
| 3 | Paso 1: selección de vuelo + ingreso de cantidad de pasajeros | Desde el listado, el usuario puede seleccionar un vuelo (botón "Reservar" o similar) y pasar a un formulario donde ingresa la cantidad de pasajeros (mínimo 1). Debe quedar visible qué vuelo fue seleccionado (número, ruta, precio). | 1 |
| 4 | Cotización en vivo: cálculo del total estimado en el frontend | A medida que el usuario define cantidad de pasajeros y, en el paso 2, selecciona equipaje por pasajero, debe mostrarse un total estimado que se recalcula automáticamente (sin recargar ni enviar nada al backend), usando `precio` del vuelo y `costo` de `/api/equipajes/`. | 1 |
| 5 | Paso 2: formulario dinámico con N bloques de pasajeros (según cantidad indicada) | Si el usuario indicó 3 pasajeros en el paso 1, el paso 2 debe generar automáticamente 3 bloques de formulario, cada uno con campos `nombre` y `documento` como mínimo. | 1 |
| 6 | Cada pasajero permite agregar equipaje desde `GET /api/equipajes/` | Dentro de cada bloque de pasajero, un selector que liste los tipos de equipaje (`tamano` y `costo`) traídos desde `/api/equipajes/`, permitiendo elegir tipo y cantidad. Puede no llevar equipaje (opcional). | 1 |
| 7 | Envío correcto de `POST /api/reservas/` con payload anidado (vuelo + pasajeros + equipaje) | Al confirmar, se envía un único `POST` a `/api/reservas/` con el body en el formato documentado: `{ "vuelo": id, "pasajeros": [{ "nombre", "documento", "equipaje": [{ "equipaje": id, "cantidad": n }] }] }`. La estructura debe coincidir exactamente con lo capturado en los pasos 1 y 2. | 1 |
| 8 | Visualización de la boleta de respuesta (total oficial calculado por el backend) | Tras el `POST` exitoso (201), se muestra una vista de "boleta" con los datos devueltos por el backend: vuelo, lista de pasajeros con su equipaje y subtotales, y el `total` oficial (no el estimado del frontend). | 1 |

### Ruta 2 - Búsqueda de reserva

| N° | Criterio | Lo que debe mostrar | Punto |
|----|----------|----------------------|-------|
| 9 | Formulario de búsqueda (documento + número de vuelo) consume `GET /api/reservas/buscar/` | Una vista separada (segunda ruta) con un formulario de 2 campos: documento y número de vuelo. Al enviarlo, se hace `GET /api/reservas/buscar/?documento=...&numero_vuelo=...` y se muestra el resultado. | 1 |
| 10 | Manejo del caso "no encontrado" (404) y, si se encuentra, alerta de fecha del vuelo con días restantes | Si la API responde 404, mostrar un mensaje claro al usuario (ej. "No se encontró la reserva"), sin errores visibles en consola ni pantalla en blanco. Si la API responde 200, además de mostrar la reserva (boleta), resaltar visualmente la fecha de salida del vuelo (ej. con un color/badge de alerta) e indicar cuántos días faltan para la fecha de vuelo respecto a la fecha actual (cálculo hecho en el frontend). | 1 |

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