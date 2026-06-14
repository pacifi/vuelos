# API Vuelos - Documentación de Endpoints

Base URL: `https://vuelos-api.multicomp.pe/api/`

---

## 1. Listar Vuelos

`GET /api/vuelos/`

Devuelve el catálogo de vuelos disponibles.

### Query params (opcional)

| Parámetro | Valores  | Descripción                         |
|-----------|----------|--------------------------------------|
| `order`   | `numero` | Ordena la lista por número de vuelo  |
| `order`   | `fecha`  | Ordena la lista por fecha de salida  |

Si no se envía `order`, se ordena por `numero` por defecto.

### Ejemplos

```
GET /api/vuelos/
GET /api/vuelos/?order=fecha
GET /api/vuelos/?order=numero
```

### Respuesta 200

```json
[
  {
    "id": 1,
    "numero": "LA2034",
    "origen": "Lima",
    "destino": "Juliaca",
    "fecha_salida": "2026-11-02T08:00:00Z",
    "fecha_llegada": "2026-11-02T09:30:00Z",
    "precio": "250.00"
  }
]
```

---

## 2. Listar Equipajes

`GET /api/equipajes/`

Devuelve el catálogo de tamaños de equipaje disponibles y su costo.

### Respuesta 200

```json
[
  { "id": 1, "tamano": "Maleta 23kg", "costo": "45.00" },
  { "id": 2, "tamano": "Maleta 10kg (mano)", "costo": "0.00" },
  { "id": 3, "tamano": "Maleta 32kg", "costo": "80.00" }
]
```

---

## 3. Listar Reservas

`GET /api/reservas/`

Devuelve todas las reservas registradas con su vuelo, pasajeros y equipaje (boleta expandida).

### Respuesta 200

```json
[
  {
    "id": 1,
    "vuelo": {
      "id": 1,
      "numero": "LA2034",
      "origen": "Lima",
      "destino": "Juliaca",
      "fecha_salida": "2026-11-02T08:00:00Z",
      "fecha_llegada": "2026-11-02T09:30:00Z",
      "precio": "250.00"
    },
    "total": "545.00",
    "creado": "2026-06-12T10:00:00Z",
    "pasajeros": [
      {
        "id": 1,
        "nombre": "Juan Perez",
        "documento": "12345678",
        "equipaje": [
          {
            "id": 1,
            "equipaje": { "id": 1, "tamano": "Maleta 23kg", "costo": "45.00" },
            "cantidad": 1,
            "subtotal": "45.00"
          }
        ]
      }
    ]
  }
]
```

---

## 4. Crear Reserva

`POST /api/reservas/`

Registra una nueva reserva con sus pasajeros y el equipaje de cada pasajero. El total se calcula automáticamente en el backend:

```
total = (vuelo.precio * cantidad_de_pasajeros) + suma(equipaje.costo * cantidad) por cada pasajero
```

### Headers

```
Content-Type: application/json
```

### Body (request)

```json
{
  "vuelo": 1,
  "pasajeros": [
    {
      "nombre": "Juan Perez",
      "documento": "12345678",
      "equipaje": [
        { "equipaje": 1, "cantidad": 1 }
      ]
    },
    {
      "nombre": "Maria Lopez",
      "documento": "87654321",
      "equipaje": [
        { "equipaje": 3, "cantidad": 1 },
        { "equipaje": 1, "cantidad": 1 }
      ]
    }
  ]
}
```

### Campos

| Campo                              | Tipo    | Requerido          | Descripción                                    |
|-------------------------------------|---------|--------------------|------------------------------------------------|
| `vuelo`                            | integer | sí                 | ID del vuelo (de `/api/vuelos/`)               |
| `pasajeros`                        | array   | sí, mín. 1         | Lista de pasajeros                             |
| `pasajeros[].nombre`               | string  | sí                 | Nombre completo del pasajero                   |
| `pasajeros[].documento`            | string  | sí                 | Documento de identidad                         |
| `pasajeros[].equipaje`             | array   | no                 | Lista de equipaje (puede ir vacío)             |
| `pasajeros[].equipaje[].equipaje`  | integer | sí (si hay equip.) | ID del tipo de equipaje (de `/api/equipajes/`) |
| `pasajeros[].equipaje[].cantidad`  | integer | sí (si hay equip.) | Cantidad de ese tipo de equipaje (mín. 1)      |

### Respuesta 201

```json
{
  "id": 5,
  "vuelo": {
    "id": 1,
    "numero": "LA2034",
    "origen": "Lima",
    "destino": "Juliaca",
    "fecha_salida": "2026-11-02T08:00:00Z",
    "fecha_llegada": "2026-11-02T09:30:00Z",
    "precio": "250.00"
  },
  "total": "670.00",
  "creado": "2026-06-12T15:30:00Z",
  "pasajeros": [
    {
      "id": 9,
      "nombre": "Juan Perez",
      "documento": "12345678",
      "equipaje": [
        {
          "id": 10,
          "equipaje": { "id": 1, "tamano": "Maleta 23kg", "costo": "45.00" },
          "cantidad": 1,
          "subtotal": "45.00"
        }
      ]
    },
    {
      "id": 10,
      "nombre": "Maria Lopez",
      "documento": "87654321",
      "equipaje": [
        {
          "id": 11,
          "equipaje": { "id": 3, "tamano": "Maleta 32kg", "costo": "80.00" },
          "cantidad": 1,
          "subtotal": "80.00"
        },
        {
          "id": 12,
          "equipaje": { "id": 1, "tamano": "Maleta 23kg", "costo": "45.00" },
          "cantidad": 1,
          "subtotal": "45.00"
        }
      ]
    }
  ]
}
```

### Cálculo del total (ejemplo)

```
Vuelo LA2034: precio = 250.00, 2 pasajeros -> 250 x 2 = 500
Equipaje: 45 (Juan) + 80 + 45 (Maria) = 170
Total = 500 + 170 = 670
```

---

## 5. Buscar Reserva (GET)

`GET /api/reservas/buscar/`

Busca una reserva a partir del documento de uno de sus pasajeros y el número de vuelo.

### Query params (obligatorios)

| Parámetro      | Tipo   | Descripción                                             |
|----------------|--------|---------------------------------------------------------|
| `documento`    | string | Documento de identidad de cualquier pasajero            |
| `numero_vuelo` | string | Número de vuelo (campo `numero` de `/api/vuelos/`)      |

### Ejemplo

```
GET /api/reservas/buscar/?documento=12345678&numero_vuelo=LA2034
```

### Respuesta 200

Devuelve la reserva más reciente que coincida (mismo formato expandido del punto 3).

### Respuesta 404 (no encontrado)

```json
{
  "detail": "No se encontró la reserva"
}
```

---

## 6. Buscar Reserva (POST)

`POST /api/reservas/buscar-post/`

Misma búsqueda que el punto 5, pero recibiendo los parámetros en el body en lugar de la query string.

### Headers

```
Content-Type: application/json
```

### Body (request)

```json
{
  "documento": "12345678",
  "numero_vuelo": "LA2034"
}
```

### Campos

| Campo          | Tipo   | Requerido | Descripción                                        |
|----------------|--------|-----------|-----------------------------------------------------|
| `documento`    | string | sí        | Documento de identidad de cualquier pasajero        |
| `numero_vuelo` | string | sí        | Número de vuelo (campo `numero` de `/api/vuelos/`)  |

### Respuesta 200

Devuelve la reserva más reciente que coincida (mismo formato expandido del punto 3).

### Respuesta 404 (no encontrado)

```json
{
  "detail": "No se encontró la reserva"
}
```
