# Modulo 1: arquitectura

## Stack obligatorio

- Python 3.12 o superior.
- Flask y Flask-SQLAlchemy con SQLAlchemy 2.
- PyMySQL como driver de MySQL y MariaDB.
- Flask-Login para sesiones web.
- Flask-WTF para formularios y CSRF.
- Flask-JWT-Extended para JWT.
- Jinja2, Bootstrap 5.3.3, Inter, Lucide Icons y JavaScript sin framework SPA.
- pytest para pruebas; Ruff para lint y formato.

## Estructura

```text
app/
  __init__.py
  config.py
  extensions.py
  security/
    tokens.py
  auth/
    routes.py
    service.py
  admin/
    routes.py
    service.py
  api/
    auth_routes.py
  main/
    routes.py
  modules/
    # Blueprints de los modulos 2 a 5
  templates/
    base.html
    auth/login.html
    main/dashboard.html
    admin/usuarios.html
  static/
    css/
    js/
tests/
```

`create_app(config=None)` configura extensiones, registra blueprints y devuelve
la aplicación. Ningún módulo crea su propia instancia Flask.

## Límites de responsabilidad

- **Blueprints:** rutas, validación de formato HTTP, autenticación y conversión
  de resultados a HTML o JSON.
- **Servicios:** autenticación, permisos y reglas de negocio.
- **Persistencia:** SQLAlchemy ORM para el usuario y consultas parametrizadas.
  Las consultas SQL requeridas por los módulos usan SQLAlchemy `text()` con
  parámetros enlazados.
- **Plantillas:** `base.html` contiene navegación y área de contenido; las
  plantillas de módulo extienden esa base.
- **JWT web:** un context processor entrega a `base.html` un JWT de 15 minutos
  para el usuario de la sesión. La plantilla lo publica en una metaetiqueta
  para que `fetch` lo use como Bearer. Las páginas autenticadas llevan
  `Cache-Control: no-store`.
- **Diseño:** [`04-UI-UX-Y-DESIGN-SYSTEM.md`](04-UI-UX-Y-DESIGN-SYSTEM.md) es
  la única fuente visual. `base.html` carga Bootstrap 5.3.3 desde jsDelivr,
  Inter desde Google Fonts y Lucide 0.468.0 desde unpkg. El Módulo 1 es
  propietario de `base.html` y de los estilos globales. Los demás módulos no
  incorporan otras paletas, fuentes o bibliotecas de iconos ni duplican
  componentes globales.
- **Módulos 2–5:** registran sus blueprints y mantienen su lógica dentro de sus
  límites; reutilizan configuración, autenticación y errores comunes.

Las rutas no contienen consultas SQL ni reglas de negocio.
El navegador no solicita JWT mediante un endpoint adicional: cada página
protegida recibe uno en el renderizado Jinja2.

## Rutas y navegación

El factory registra los blueprints `auth`, `api`, `main` y `admin`. Los módulos
2–5 registran sus blueprints en el mismo factory; no crean aplicaciones Flask
separadas.

La navegación central usa estos nombres de endpoint:

| Sección | Endpoint | Permiso |
|---|---|---|
| Inicio | `main.dashboard` | Sesión |
| Puntos de acopio | `puntos.listar` | Sesión |
| Materiales | `materiales.listar` | Sesión |
| Entregas | `entregas.listar` | Sesión |
| Retiros | `retiros.listar` | Sesión |
| Reportes | `reportes.index` | Sesión |
| Usuarios | `admin.usuarios` | Admin |

Si un endpoint de módulo no está registrado, la sección se muestra deshabilitada.
Los módulos que se integren deben implementar el endpoint indicado.

## Base de datos

La aplicación usa el esquema existente en
[`../../bd/01_schema.sql`](../../bd/01_schema.sql). La autenticación consulta
`usuario.id_usuario`, `nombre`, `email`, `password_hash` y `rol`.

El esquema es la fuente de verdad: el modelo ORM mapea esas columnas, no las
renombra ni las recrea. El seed de usuarios se encuentra en
[`../../bd/02_seed.sql`](../../bd/02_seed.sql). La aplicación no ejecuta
`DROP DATABASE`, scripts de esquema ni `create_all()` al iniciar.

La creación del esquema requiere una cuenta administrativa de MySQL/MariaDB.
El seed y la aplicación usan una cuenta con permisos `SELECT`, `INSERT`,
`UPDATE` y `DELETE` únicamente sobre `reciclaje.*`; no requiere permisos para
crear o eliminar bases de datos ni para modificar el esquema.
En desarrollo local, `reciclaje_app@localhost` no tiene contraseña. Esta
configuración no se usa en producción.

Las pruebas usan SQLite en memoria con el modelo ORM. Las verificaciones de
compatibilidad del esquema se ejecutan contra MySQL/MariaDB de prueba cuando
se configure `TEST_DATABASE_URL`.

## Configuración

Variables obligatorias:

- `APP_ENV`: exactamente `development`, `testing` o `production`.
- `SECRET_KEY`: al menos 32 bytes UTF-8 para sesiones y formularios.
- `JWT_SECRET_KEY`: al menos 32 bytes UTF-8, distinta de `SECRET_KEY`.
- `DATABASE_URL`: URI MySQL/MariaDB con el driver PyMySQL y la cuenta de
  aplicación.

Formato local: `mysql+pymysql://reciclaje_app@localhost:3306/reciclaje?charset=utf8mb4`.
En producción, la URI usa una contraseña definida en la configuración del
entorno.

En producción, `SESSION_COOKIE_SECURE=True`; la aplicación rechaza el inicio si
está desactivado. Las cookies también usan `HttpOnly=True` y `SameSite=Lax`.
Los secretos se cargan del entorno y nunca se guardan en Git. `.env` se permite
solo en desarrollo y queda ignorado.

La aplicación falla al iniciar si falta una variable obligatoria. No usa
credenciales ni claves por defecto.

## Integración

El factory registra los blueprints de módulos disponibles. Cada módulo publica
sus endpoints y enlaces de navegación; el dashboard presenta solo los módulos
registrados y autorizados. No duplica sus consultas ni simula datos de módulos
ausentes.
