# Contrato compartido: autenticación y API

## Autenticación

La interfaz Jinja2 usa sesión Flask. La API usa JWT Bearer. La sesión web no
autoriza escrituras de API.

- Todas las rutas HTML privadas requieren sesión Flask.
- Todos los endpoints `/api/v1` requieren JWT, excepto
  `POST /api/v1/auth/login`.
- `POST`, `PUT` y `DELETE` siempre requieren JWT válido.
- Las páginas Jinja2 autenticadas reciben un JWT al renderizarse y lo exponen
  mediante una metaetiqueta de `base.html`.
- Un JWT dura 15 minutos. No hay refresh token ni revocación en servidor en el
  MVP; después de logout, un JWT ya emitido puede usarse hasta que expire.
- El JWT identifica al usuario por `id_usuario`. Cada solicitud obtiene el rol
  actual desde la base de datos.
- El algoritmo es HS256 y la clave proviene de `JWT_SECRET_KEY`.

## Endpoints de autenticación

### Web

- `GET /login`: muestra formulario.
- `POST /login`: recibe `email` y `password` de formulario; valida credenciales,
  inicia sesión Flask y redirige a `/`.
- `POST /logout`: requiere sesión y CSRF; cierra sesión y redirige a `/login`.
- Login y logout validan CSRF.

Credenciales inválidas muestran un único mensaje: «Correo o contraseña
incorrectos». No se indica si el correo está registrado.

### API

#### `POST /api/v1/auth/login`

Request:

```json
{
  "email": "persona@example.com",
  "password": "..."
}
```

Respuesta `200`:

```json
{
  "access_token": "<jwt>",
  "token_type": "Bearer",
  "expires_in": 900,
  "user": {
    "id": 1,
    "nombre": "Nombre Apellido",
    "email": "persona@example.com",
    "rol": "operador"
  }
}
```

`401` para credenciales incorrectas; `422` para campos ausentes o inválidos.

#### `GET /api/v1/auth/me`

Requiere JWT. Devuelve `200` y los campos públicos del usuario; devuelve `401`
si el token falta, es inválido, expiró o el usuario ya no existe.

Ninguna respuesta contiene `password_hash`.

## Uso del JWT en el navegador

Cada página privada renderizada por Jinja2 incluye un JWT de 15 minutos en la
metaetiqueta `api-access-token`. JavaScript lee el valor y envía
`Authorization: Bearer <token>` en sus llamadas `fetch`. La página no se cachea.
El token no se guarda en `localStorage`, `sessionStorage` ni en cookies. Al
recargar una página, el servidor emite un token nuevo mientras la sesión siga
vigente.

Las solicitudes web basadas en cookies validan CSRF. Las solicitudes API
autenticadas mediante Bearer no usan cookies.

## Métodos y autorización

- `GET`: lectura; requiere JWT.
- `POST`: creación; requiere JWT. La única excepción es
  `POST /api/v1/auth/login`, que valida credenciales y emite JWT.
- `PUT`: reemplazo/actualización completa; requiere JWT.
- `DELETE`: eliminación; requiere JWT.
- `PATCH` no se usa en el contrato del proyecto.

Roles:

- `admin`: CRUD de puntos y tipos de material.
- `admin`: consultar usuarios y cambiar su rol.
- `operador` y `admin`: operaciones de entregas y retiros.
- `operador` y `admin`: lectura de stock e informes.
- Solo `admin` puede ejecutar las rutas administrativas.

El servidor responde `403` cuando un usuario autenticado carece del permiso.
La visibilidad de enlaces no implementa autorización.

## Usuarios y roles

### `GET /api/v1/usuarios`

Requiere JWT de `admin`. Responde `200`:

```json
{
  "items": [
    {
      "id": 1,
      "nombre": "Nombre Apellido",
      "email": "persona@example.com",
      "rol": "admin"
    }
  ]
}
```

La respuesta nunca incluye `password_hash`.

### `PUT /api/v1/usuarios/{id}`

Requiere JWT de `admin`. Acepta únicamente el campo `rol`:

```json
{
  "rol": "operador"
}
```

Los valores válidos son `admin` y `operador`. Devuelve `200` con el usuario
actualizado, `404` si el usuario no existe, `422` si el rol no es válido y
`409` si el cambio eliminaría al último administrador. No permite cambiar otros
campos ni eliminar usuarios. El cambio se ejecuta en una transacción que
bloquea las filas de usuarios admin antes de contar y actualizar; así se impide
que dos solicitudes concurrentes eliminen todos los administradores.

## Respuestas de error JSON

Formato:

```json
{
  "error": {
    "code": "VALIDATION_ERROR",
    "message": "Los datos enviados no son válidos",
    "fields": {
      "email": "Formato inválido"
    }
  }
}
```

Status:

- `400`: JSON malformado o CSRF inválido.
- `401`: autenticación ausente o inválida.
- `403`: rol insuficiente.
- `404`: recurso inexistente.
- `409`: conflicto de unicidad o estado.
- `413`: cuerpo mayor que 1 MiB.
- `422`: validación semántica.
- `500`: error inesperado, sin SQL ni stack trace en la respuesta.

La API acepta JSON UTF-8. Todas las consultas usan parámetros enlazados. No se
habilita CORS.

## Contraseñas y logs

Las contraseñas se guardan con Werkzeug `generate_password_hash` y se verifican
con `check_password_hash`. Nunca se registran contraseñas, hashes, JWT, cookies
ni secretos. Los errores de autenticación no revelan detalles de cuenta.
