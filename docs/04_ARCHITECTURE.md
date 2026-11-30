# 04 — Architecture

## Objetivo

Definir una arquitectura modular, verificable y simple para implementar el sistema con Flask, MySQL/MariaDB y separación clara entre rutas, servicios, persistencia y presentación.

## Stack decidido

- Lenguaje: Python 3.12+.
- Framework web: Flask.
- Base de datos: MySQL 8.0.16+ o MariaDB 10.2+.
- Acceso SQL: SQLAlchemy o consultas SQL explícitas mediante MySQL Connector.
- Autenticación: Flask session más cookies seguras.
- API: JSON para operaciones que requieran integración.
- Plantillas: Jinja2.
- Estilos: CSS propio según `02_DESIGN_SYSTEM.md`.
- JavaScript: vanilla para mejoras progresivas; sin framework SPA obligatorio.
- Pruebas: pytest y pytest-flask.

## Estructura recomendada

```text
app/
├── __init__.py
├── config.py
├── extensions.py
├── models/
├── repositories/
├── services/
├── blueprints/
│   ├── auth/
│   ├── entregas/
│   ├── retiros/
│   ├── reportes/
│   ├── stock/
│   └── admin/
├── templates/
├── static/
│   ├── css/
│   └── js/
├── schemas/
└── exceptions.py

tests/
├── unit/
├── integration/
└── fixtures/

migrations/
01_schema.sql
02_seed.sql
03_consultas.sql
```

## Responsabilidades

### Blueprints

- Definir rutas HTTP y métodos.
- Validar formato básico de entrada.
- Invocar servicios.
- Transformar resultados a HTML o JSON.
- Traducir errores de dominio a códigos HTTP.

No contienen reglas de negocio ni SQL directo.

### Services

- Implementar reglas de negocio.
- Coordinar operaciones con transacciones.
- Autorizar acciones por rol.
- Validar fechas, estados y relaciones.
- Lanzar excepciones de dominio.

### Repositories

- Ejecutar consultas y escrituras.
- Mantener filtros y agrupaciones.
- Evitar que la capa HTTP dependa de SQLAlchemy o SQL crudo.
- Mapear resultados a modelos o DTO simples.

### Models

- Representar entidades persistidas.
- Definir relaciones y restricciones cercanas al modelo.
- Mantener tipos y conversiones.

Las restricciones críticas deben existir tanto en SQL como en validación Python.

## Inicialización

Crear la aplicación mediante un factory `create_app(config=None)`.

Configurar:

- clave secreta de sesión;
- URI de base de datos;
- entorno;
- cookies seguras;
- logging;
- extensiones;
- blueprints;
- manejadores de error.

Usar diferentes configuraciones para test, development y production.

## Flujo de una solicitud

```text
Cliente
  -> Blueprint / ruta
  -> validación de entrada
  -> autorización
  -> Service
  -> Repository
  -> MySQL
  -> DTO / modelo
  -> HTML o JSON
```

## Transacciones críticas

### Crear entrega

1. Validar peso, estado y relaciones.
2. Si estado es `retirado`, validar retiro existente y fecha.
3. Insertar entrega.
4. Confirmar transacción.
5. Lanzar conflicto si una entidad cambia mientras se valida.

### Crear retiro

1. Validar fecha y destino.
2. Leer entregas seleccionadas.
3. Bloquear filas o usar una transacción aislada.
4. Revalidar que estén almacenadas.
5. Revalidar que su fecha no sea posterior al retiro.
6. Insertar retiro.
7. Asociar entregas y cambiar estado.
8. Confirmar todo.

Ante cualquier fallo:

- revertir inserción y cambios;
- no crear retiros parciales;
- devolver error accionable;
- registrar el error sin datos sensibles.

## Concurrencia

- Usar transacciones para retirar entregas.
- Leer entregas elegibles dentro de la transacción.
- Bloquear registros relevantes con `SELECT FOR UPDATE` si el motor lo permite.
- Revalidar estado antes de actualizar.
- Usar restricciones SQL como barrera final.

## Autenticación y autorización

- Contraseñas con Werkzeug `generate_password_hash` y `check_password_hash`.
- Nunca registrar contraseñas ni hash en logs.
- Sesión firmada y restaurada por un usuario activo.
- Cookies `HttpOnly`, `SameSite=Lax` y `Secure=True` en producción.
- Regenerar identificador de sesión después de iniciar sesión.
- Validar autorización en backend en cada ruta administrativa.
- La verificación de UI no sustituye la autorización del servidor.

### Roles

- `admin`: gestión completa de MVP.
- `operador`: entregas, retiros, stock y reportes.

## API

La API debe exponer JSON con prefijo `/api/v1`.

Entidades mínimas:

- auth;
- puntos-acopio;
- tipos-material;
- entregas;
- retiros;
- reportes;
- stock.

Usar códigos HTTP coherentes:

- `200`, `201`, `204`;
- `400`, `401`, `403`, `404`;
- `409` para conflictos de estado o concurrencia;
- `422` para validación semántica;
- `500` solo para errores internos.

Respuestas de error:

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

No exponer SQL, rutas internas ni stack traces.

## Persistencia

Usar las tablas existentes:

- `usuario`
- `punto_acopio`
- `tipo_material`
- `retiro`
- `entrega`

Validaciones SQL obligatorias:

- peso mayor que cero;
- estados permitidos;
- estado/retiro coherentes;
- claves únicas;
- claves foráneas restrictivas;
- usuario registrador válido.

La aplicación debe validar ambas fechas antes de asociaciones nuevas.

## Consultas y reportes

Mantener reportes en repositories específicos.

- Usar parámetros preparados.
- Nunca concatenar filtros del usuario en SQL.
- Usar rangos inclusivos.
- Ordenar agrupaciones de manera determinista.
- Usar índices de fecha y estado existentes.
- Agregar índices solo con una consulta real que los justifique.

Las consultas semilla de `03_consultas.sql` funcionan como casos de aceptación.

## Validación

Validar en dos niveles:

1. Entrada y presentación.
2. Dominio y persistencia.

No confiar en validación JavaScript o HTML.

Campos críticos:

- email válido y único;
- peso positivo y decimal;
- estado permitido;
- existencia de punto y material;
- fecha válida;
- retiro compatible;
- rol permitido.

## Manejo de errores

Catálogo mínimo:

- `VALIDATION_ERROR`
- `UNAUTHENTICATED`
- `FORBIDDEN`
- `NOT_FOUND`
- `CONFLICT`
- `INTEGRALITY_VIOLATION`
- `INTERNAL_ERROR`

No duplicar reglas HTTP dentro de servicios.

## Logging

Registrar:

- autenticaciones fallidas;
- acciones administrativas;
- creación de entregas y retiros;
- asociaciones y cambios de estado;
- errores internos;
- respuestas 403 y 409 relevantes.

No registrar:

- contraseñas;
- hashes;
- cookies;
- contenido innecesario de payload;
- secretos de configuración.

## Configuración

Variables obligatorias:

- `APP_ENV`
- `SECRET_KEY`
- `DATABASE_URL`
- `SESSION_COOKIE_SECURE`

Usar `.env` solo en desarrollo y un sistema de secretos en producción.

## Pruebas

### Unitarias

- Validación de peso.
- Estados permitidos.
- Compatibilidad entre fechas.
- Permisos por rol.
- Cálculos de stock.

### Integración

- CRUD de puntos y materiales.
- Registro de entrega.
- Registro de retiro y cambio de estado.
- Rechazo de retiro inconsistente.
- Restricciones SQL.
- Reportes contra datos semilla.

### Seguras

- Acceso sin autenticación.
- Operador accediendo a ruta admin.
- Prohibición de eliminación referenciada.
- Repetición de operación concurrente.

## Despliegue

- Servidor WSGI para producción.
- Un proceso web detrás de proxy reverso.
- SSL obligatorio.
- Base de datos con backups.
- Migraciones reproducibles.
- Configuración por variables de entorno.
- Health check básico.

## Dependencias

Dependencias iniciales mínimas:

- Flask
- Flask-SQLAlchemy o mysql-connector-python
- Werkzeug
- pytest
- pytest-flask

Evitar librerías de UI o JavaScript adicionales sin necesidad explícita.
