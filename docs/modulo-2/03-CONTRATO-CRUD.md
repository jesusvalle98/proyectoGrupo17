# Módulo 2: contrato CRUD

Todas las páginas requieren sesión. Las rutas de escritura requieren rol `admin`. Los formularios usan `application/x-www-form-urlencoded` y token CSRF.

## Puntos de acopio

| Método | Ruta | Permiso | Resultado |
|---|---|---|---|
| GET | `/puntos/` | Sesión | Lista puntos ordenados por nombre |
| GET | `/puntos/nuevo` | Admin | Formulario de alta |
| POST | `/puntos/nuevo` | Admin + CSRF | Crea un punto |
| GET | `/puntos/{id_punto}/editar` | Admin | Formulario de edición |
| POST | `/puntos/{id_punto}/editar` | Admin + CSRF | Actualiza un punto |
| POST | `/puntos/{id_punto}/eliminar` | Admin + CSRF | Elimina si no tiene entregas |

Campos:

- `nombre`: obligatorio, texto recortado, máximo 100 caracteres, único.
- `direccion`: obligatorio, texto recortado, máximo 200 caracteres.

## Tipos de materiales

| Método | Ruta | Permiso | Resultado |
|---|---|---|---|
| GET | `/materiales/` | Sesión | Lista materiales ordenados por nombre |
| GET | `/materiales/nuevo` | Admin | Formulario de alta |
| POST | `/materiales/nuevo` | Admin + CSRF | Crea un material |
| GET | `/materiales/{id_tipo}/editar` | Admin | Formulario de edición |
| POST | `/materiales/{id_tipo}/editar` | Admin + CSRF | Actualiza un material |
| POST | `/materiales/{id_tipo}/eliminar` | Admin + CSRF | Elimina si no tiene entregas |

Campos:

- `nombre`: obligatorio, texto recortado, máximo 50 caracteres, único.

## Respuestas y errores

- Registro/edición correctos: mensaje flash `success` y redirección al listado.
- Campo obligatorio o longitud inválida: mensaje flash `warning`; se conserva el formulario.
- Nombre duplicado: mensaje flash `danger`.
- Eliminación bloqueada por entregas: mensaje flash `warning`.
- Identificador inexistente: HTTP `404`.
- Usuario sin sesión: redirección al login.
- Operador que intenta escribir: HTTP `403`.
- POST sin token CSRF válido: HTTP `400` mediante el manejador común.

Los servicios no reciben datos sin validar y hacen `rollback()` ante errores de integridad.
