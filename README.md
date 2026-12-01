# proyectoGrupo17

## Aplicación Flask

La aplicación se crea con `app.create_app(config=None)`. El entorno se selecciona
con `APP_ENV`: `development` (predeterminado), `test` o `production`.

### Configuración

- `APP_ENV`: entorno `development` (predeterminado), `test` o `production`.
- `SECRET_KEY`: clave de firma de Flask, obligatoria en producción. No la subas
  al repositorio.
- `DATABASE_URL`: URL MySQL o MariaDB que termina en `/reciclaje`. Es obligatoria
  para inicializar la base.
- `SESSION_COOKIE_SECURE`: activa `Secure` en la cookie de sesión. Por defecto
  está desactivada en desarrollo y activada en producción. Acepta `true`/`false`,
  `1`/`0`, `yes`/`no` y `on`/`off`.

La aplicación no carga archivos `.env` automáticamente. Configure estas variables
en el entorno del proceso. Por ejemplo, para desarrollo:

```bash
export APP_ENV=development
export SECRET_KEY='cambiar-por-un-secreto-local'
python -m flask --app 'app:create_app()' run
```

El endpoint `GET /health` devuelve `200` con `{"status": "ok"}`. Los errores HTTP
y los errores inesperados usan una respuesta JSON centralizada; los detalles
internos no se envían al cliente.

### Base de datos MySQL o MariaDB

Instala las dependencias y configura `DATABASE_URL`. Codifica caracteres
especiales de usuario o contraseña usando URL-encoding. Configura la URL que
corresponda al servidor:

```bash
# MySQL
export DATABASE_URL='mysql+mysqlconnector://usuario:clave@localhost:3306/reciclaje'
python -m scripts.init_db
```

Para MariaDB, utiliza en su lugar:

```bash
export DATABASE_URL='mariadb+mariadbconnector://usuario:clave@localhost:3306/reciclaje'
python -m scripts.init_db
```

La cuenta de base de datos necesita permiso para crear bases de datos y tablas.
La inicialización aplica `bd/01_schema.sql` y `bd/02_seed.sql`. Por seguridad,
si `reciclaje` ya existe el comando se detiene sin modificarla. El inicializador
omite la sentencia `DROP DATABASE` del archivo de esquema en su modo seguro. Para
borrarla y recrearla explícitamente junto con sus datos, ejecuta:

```bash
python -m scripts.init_db --reset
```

`--reset` elimina de forma permanente la base `reciclaje` existente.

### Pruebas

```bash
python -m pip install -r requirements-dev.txt
python -m pytest
```
