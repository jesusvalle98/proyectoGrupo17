# 06 — API Spec

## Base

- Versión: `/api/v1`
- Formato: JSON.
- Codificación: UTF-8.
- Fechas: `YYYY-MM-DD`.
- Pesos: número JSON con máximo dos decimales.
- Identificadores: enteros positivos.

## Autenticación

Usar sesión segura como contrato principal. La API puede aceptar también bearer JWT si se implementa después sin cambiar los recursos.

Cookies de sesión:

- `HttpOnly: true`
- `SameSite=Lax`
- `Secure: true` en producción

### `POST /api/v1/auth/login`

Request:

```json
{
  "email": "gabriela.mamani@reciclaje.bo",
  "password": "Reciclaje2026"
}
```

Responses:

- `200`: autenticado.
- `401`: credenciales inválidas.
- `422`: email o contraseña ausentes.

Respuesta `200`:

```json
{
  "user": {
    "id": 1,
    "nombre": "Gabriela Mamani Condori",
    "email": "gabriela.mamani@reciclaje.bo",
    "rol": "admin"
  }
}
```

### `POST /api/v1/auth/logout`

- `204`: sesión cerrada.
- `401`: si no existe sesión válida.

### `GET /api/v1/auth/me`

- `200`: usuario actual.
- `401`: no autenticado.

No incluir `password_hash` en ninguna respuesta.

## Formato de listas

```json
{
  "items": [],
  "page": 1,
  "page_size": 25,
  "total": 0
}
```

Parámetros comunes:

- `page`, entero, mínimo 1.
- `page_size`, entero entre 1 y 100.
- `sort`, nombre de campo permitido.
- `order`, `asc` o `desc`.

No aceptar nombres de orden arbitrarios que puedan afectar SQL.

## Puntos de acopio

### `GET /api/v1/puntos-acopio`

Roles: autenticado.

Respuesta `200`:

```json
[
  {
    "id": 1,
    "nombre": "Acopio Plaza Avaroa",
    "direccion": "Av. 20 de Octubre esq. Av. Ecuador, Sopocachi"
  }
]
```

### `POST /api/v1/puntos-acopio`

Rol: `admin`.

Request:

```json
{
  "nombre": "Acopio Nuevo",
  "direccion": "Dirección completa"
}
```

Responses:

- `201`;
- `422` para validación;
- `409` si el nombre ya existe.

### `GET /api/v1/puntos-acopio/{id}`

- `200`;
- `404`.

### `PATCH /api/v1/puntos-acopio/{id}`

Rol: `admin`.

Permite `nombre` y `direccion`.

### `DELETE /api/v1/puntos-acopio/{id}`

Rol: `admin`.

- `204` si no está referenciado.
- `409` si tiene entregas.

## Tipos de material

### `GET /api/v1/tipos-material`

Roles: autenticado.

### `POST /api/v1/tipos-material`

Rol: `admin`.

Request:

```json
{
  "nombre": "Metal"
}
```

### `GET /api/v1/tipos-material/{id}`

### `PATCH /api/v1/tipos-material/{id}`

Rol: `admin`.

### `DELETE /api/v1/tipos-material/{id}`

Rol: `admin`.

- `204` si no está referenciado.
- `409` si tiene entregas.

## Usuarios

### `GET /api/v1/usuarios`

Rol: `admin`.

No incluir hash.

### `POST /api/v1/usuarios`

Rol: `admin`.

Request:

```json
{
  "nombre": "Ana Pérez",
  "email": "ana.perez@reciclaje.bo",
  "password": "ClaveInicial2026",
  "rol": "operador"
}
```

Validaciones:

- nombre obligatorio;
- email válido y único;
- contraseña obligatoria;
- rol `admin` o `operador`.

### `PATCH /api/v1/usuarios/{id}`

Rol: `admin`.

Permite nombre, email y rol. No permite enviar el hash directamente.

## Entregas

### `GET /api/v1/entregas`

Roles: autenticado.

Filtros:

- `fecha_inicio`
- `fecha_fin`
- `responsable`
- `id_punto`
- `id_tipo`
- `estado`
- `peso_minimo`

Ejemplo:

```text
GET /api/v1/entregas?estado=almacenado&fecha_inicio=2026-11-01&fecha_fin=2026-11-30
```

Respuesta:

```json
{
  "items": [
    {
      "id": 18,
      "fecha": "2026-11-15",
      "responsable": "María Condori",
      "peso_kg": 44.90,
      "estado": "almacenado",
      "punto": {
        "id": 4,
        "nombre": "Acopio Plaza Villarroel"
      },
      "material": {
        "id": 3,
        "nombre": "Vidrio"
      },
      "retiro": null,
      "registrado_por": {
        "id": 3,
        "nombre": "Valeria Choque Apaza"
      }
    }
  ],
  "page": 1,
  "page_size": 25,
  "total": 7
}
```

### `POST /api/v1/entregas`

Roles: autenticado.

Request:

```json
{
  "fecha": "2026-11-30",
  "responsable": "Ana Pérez",
  "peso_kg": 75.50,
  "id_punto": 1,
  "id_tipo": 2,
  "estado": "almacenado",
  "id_retiro": null
}
```

Responses:

- `201`;
- `422` validación;
- `404` si una relación no existe;
- `409` si estado y retiro son incompatibles.

### `GET /api/v1/entregas/{id}`

Roles: autenticado.

Incluye retiro asociado y usuario registrador.

### `PATCH /api/v1/entregas/{id}`

Roles: autenticado.

Permitir edición solo de:

- fecha;
- responsable;
- peso;
- punto;
- material.

No permitir cambiar directamente estado o retiro mediante este endpoint. Usar el flujo de retiro.

### `GET /api/v1/entregas/pendientes`

Roles: autenticado.

Devuelve entregas `almacenado` con `dias_en_acopio`.

## Retiros

### `GET /api/v1/retiros`

Roles: autenticado.

Respuesta incluye cantidad de entregas y peso total.

### `POST /api/v1/retiros`

Roles: autenticado.

Request:

```json
{
  "fecha_retiro": "2026-12-01",
  "destino": "Planta de acopio Senkata",
  "entregas": [18, 19, 20]
}
```

Comportamiento:

1. Todas las entregas deben estar almacenadas.
2. Todas las fechas deben ser menores o iguales a la fecha de retiro.
3. Todas deben existir.
4. Crear retiro.
5. Asociar entregas.
6. Cambiar estado a `retirado`.

Responses:

- `201`;
- `422` si falta fecha o entrega;
- `404` si una entrega no existe;
- `409` si una entrega ya fue retirada o tiene fecha posterior.

Respuesta `201`:

```json
{
  "id": 5,
  "fecha_retiro": "2026-12-01",
  "destino": "Planta de acopio Senkata",
  "entregas_retiradas": 3,
  "total_kg": 213.15
}
```

### `GET /api/v1/retiros/{id}`

Roles: autenticado.

Incluye usuario responsable y entregas retiradas.

## Stock

### `GET /api/v1/stock`

Roles: autenticado.

Filtra:

- `id_punto`
- `id_tipo`

Respuesta:

```json
[
  {
    "punto": "Acopio Plaza Avaroa",
    "material": "Plástico",
    "kg_almacenados": 58.25
  }
]
```

## Reportes

### `GET /api/v1/reportes/periodo`

Parámetros:

- `fecha_inicio`
- `fecha_fin`

Respuesta:

```json
{
  "total_entregas": 12,
  "total_kg": 1050.50
}
```

### `GET /api/v1/reportes/por-material`

Agrupa por `tipo_material`.

### `GET /api/v1/reportes/por-punto`

Agrupa por `punto_acopio`.

### `GET /api/v1/reportes/por-responsable`

Incluye cantidad, total y promedio.

### `GET /api/v1/reportes/por-estado`

Incluye kilogramos por estado dentro del rango.

### `GET /api/v1/reportes/evolucion-mensual`

Parámetro opcional:

- `fecha_inicio`
- `fecha_fin`

Retorna mes, cantidad y kilogramos.

### `GET /api/v1/reportes/punto-material`

Parámetros opcionales:

- `id_punto`
- `id_tipo`

## Errores

Formato único:

```json
{
  "error": {
    "code": "VALIDATION_ERROR",
    "message": "Los datos enviados no son válidos",
    "fields": {
      "peso_kg": "Debe ser mayor que cero"
    }
  }
}
```

Catálogo:

| Código HTTP | Código interno | Uso |
|---|---|---|
| 400 | `BAD_REQUEST` | JSON o parámetros inválidos |
| 401 | `UNAUTHENTICATED` | Sin sesión válida |
| 403 | `FORBIDDEN` | Rol insuficiente |
| 404 | `NOT_FOUND` | Recurso inexistente |
| 409 | `CONFLICT` | Estado, nombre o concurrencia incompatible |
| 422 | `VALIDATION_ERROR` | Validación semántica |
| 500 | `INTERNAL_ERROR` | Error interno |

No incluir trazas ni SQL.

## Validación de fechas

- Fecha inicio y fin válidas.
- Fecha inicio menor o igual a fecha fin.
- Fechas de entrega válidas.
- Fecha de retiro no anterior a ninguna entrega asociada.

## Idempotencia

No implementar idempotencia automática en el MVP.

Crear retiro requiere confirmación del cliente y bloqueo del servidor. Si se repite la solicitud:

- la primera entrega fue retirada;
- las siguientes solicitudes devuelven `409`.

## Permisos

| Recurso | Operador | Admin |
|---|---:|---:|
| Consultar puntos y materiales | Sí | Sí |
| Crear/editar puntos y materiales | No | Sí |
| Consultar entregas | Sí | Sí |
| Crear/editar entregas | Sí | Sí |
| Consultar retiros | Sí | Sí |
| Crear retiros | Sí | Sí |
| Consultar stock | Sí | Sí |
| Consultar reportes | Sí | Sí |
| Administrar usuarios | No | Sí |

## Compatibilidad

- Mantener nombres existentes de tablas y campos SQL.
- Exponer identificadores como `id` en JSON.
- No devolver nombres internos SQL en errores.
- Agregar campos sin romper clientes existentes solo cuando se amplíe la API.
