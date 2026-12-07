# Sistema de Gestión de Residuos Reciclables

Aplicación Flask con MySQL, páginas Jinja2 y API REST JSON. Los cambios de
estado de la API requieren JWT.

## Requisitos

- Python 3.12 o superior.
- MySQL 8.0.16 o superior, o MariaDB 10.2 o superior.
- Git.

## Instalación del entorno

### Linux y macOS

```bash
git clone https://github.com/jesusvalle98/proyectoGrupo17.git
cd proyectoGrupo17
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -e ".[dev]"
cp .env.example .env
```

### Windows PowerShell

```powershell
git clone https://github.com/jesusvalle98/proyectoGrupo17.git
cd proyectoGrupo17
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -e ".[dev]"
Copy-Item .env.example .env
```

En Windows CMD, la activación del entorno virtual se realiza con
`.venv\Scripts\activate.bat` y la copia del archivo con `copy .env.example .env`.

## Claves de aplicación

Generar dos claves distintas:

```bash
python -c "import secrets; print(secrets.token_urlsafe(32))"
```

Configurar `.env` con las claves generadas y la URI local de MySQL/MariaDB en
`DATABASE_URL`. Cada clave debe tener al menos 32 bytes y ambas deben ser
distintas. La URI usa el usuario de aplicación `reciclaje_app`. Para desarrollo,
`SESSION_COOKIE_SECURE=false`. `APP_ENV` admite `development`, `testing` o
`production`.

`.env` contiene configuración sensible y está excluido del control de
versiones.

## Base de datos

`bd/01_schema.sql` elimina y vuelve a crear la base de datos `reciclaje`.
Su ejecución requiere una cuenta administrativa y está limitada a una base
local desechable sin datos que deban conservarse.

### 1. Crear el esquema

Ejecutar desde la raíz del repositorio. La redirección `<` envía el archivo SQL
al cliente; no requiere abrir el prompt interactivo.

Linux con autenticación local por socket:

```bash
sudo mariadb < bd/01_schema.sql
```

Windows CMD o sistemas con autenticación por contraseña:

```cmd
mariadb -u root -p < bd\01_schema.sql
```

En Windows, `mariadb.exe` debe estar en `PATH` o debe usarse MariaDB Client
desde el menú de inicio. PowerShell no admite `<` como redirección de entrada;
ejecutar estos comandos desde CMD.

### 2. Crear la cuenta de aplicación

Abrir el cliente administrativo (`sudo mariadb` en Linux con autenticación
local por socket; `mariadb -u root -p` en Windows CMD) y ejecutar:

```sql
CREATE USER IF NOT EXISTS 'reciclaje_app'@'localhost' IDENTIFIED BY '';
ALTER USER 'reciclaje_app'@'localhost' IDENTIFIED BY '';
GRANT SELECT, INSERT, UPDATE, DELETE ON reciclaje.* TO 'reciclaje_app'@'localhost';
EXIT;
```

La cuenta de aplicación no tiene contraseña y usa permisos de lectura y
escritura sobre `reciclaje`. Esta configuración es únicamente para desarrollo
local; MariaDB debe permanecer accesible solo desde la máquina local. No usarla
en producción ni exponer el servidor de base de datos a la red.

### 3. Cargar datos de demostración

Ejecutar el seed con la cuenta de aplicación:

```bash
mariadb -u reciclaje_app reciclaje < bd/02_seed.sql
```

En Windows CMD:

```cmd
mariadb -u reciclaje_app reciclaje < bd\02_seed.sql
```

`bd/02_seed.sql` contiene cuentas y datos de demostración para desarrollo; no
forma parte del aprovisionamiento de producción.

Configurar `DATABASE_URL` en `.env` con el usuario `reciclaje_app` y sin
contraseña:

```text
mysql+pymysql://reciclaje_app@localhost:3306/reciclaje?charset=utf8mb4
```

## Ejecución

Iniciar el servidor de desarrollo con el entorno virtual activo:

```bash
python -m flask --app app run --debug
```

El servidor queda disponible en `http://127.0.0.1:5000`. Las cuentas y
credenciales siguientes están disponibles después de cargar `bd/02_seed.sql`.
Son solo para desarrollo local y no deben usarse en producción.

| Rol | Correo |
|---|---|
| Administrador | `gabriela.mamani@reciclaje.bo` |
| Operador | `diego.quispe@reciclaje.bo` |
| Operador | `valeria.choque@reciclaje.bo` |
| Operador | `marco.villca@reciclaje.bo` |

Contraseña para todas las cuentas: `Reciclaje2026`.

## Pruebas

La suite principal utiliza SQLite en memoria y no requiere una instancia de
base de datos activa:

```bash
python -m pytest
python -m ruff check .
python -m ruff format --check .
```

Las pruebas de integración con MySQL/MariaDB requieren `TEST_DATABASE_URL`
apuntando a una base de pruebas aislada.

## Configuración

La aplicación carga `.env` automáticamente. Variables obligatorias:

| Variable | Uso |
|---|---|
| `APP_ENV` | `development`, `testing` o `production` |
| `SECRET_KEY` | Firma de sesiones y CSRF |
| `JWT_SECRET_KEY` | Firma de JWT; distinta de `SECRET_KEY` |
| `DATABASE_URL` | URI SQLAlchemy para MySQL/MariaDB y usuario de aplicación |
| `SESSION_COOKIE_SECURE` | `false` en desarrollo; `true` en producción |

En `.env`, configurar `DATABASE_URL` con esta URI. Es un valor de configuración,
no un comando para ejecutar en la terminal:

```dotenv
DATABASE_URL=mysql+pymysql://reciclaje_app@localhost:3306/reciclaje?charset=utf8mb4
```

En producción, `SESSION_COOKIE_SECURE=true` es obligatorio. Las claves
secretas deben ser distintas y tener al menos 32 bytes. `DATABASE_URL` debe
usar el esquema `mysql+pymysql` y una cuenta propia con contraseña; no debe usar
la cuenta administrativa de MySQL/MariaDB ni la cuenta local sin contraseña.

Los caracteres reservados del usuario o la contraseña deben codificarse en la
URI.

## Estructura

```text
app/
  admin/       Gestión de roles y usuarios
  api/         Autenticación JWT y endpoints JSON
  auth/        Login y logout web
  main/        Dashboard y navegación
  modules/     Blueprints de los módulos 2–5
  templates/   base.html y vistas Jinja2
  static/      CSS y JavaScript compartidos
bd/            Esquema, seed y consultas SQL
docs/modulo-1/ Especificaciones de implementación del Módulo 1
tests/         Pruebas automáticas
```

`create_app(config=None)` configura extensiones y registra los blueprints. No
ejecuta scripts SQL ni crea tablas al iniciar. El esquema vigente es
`bd/01_schema.sql`.

## Integración de módulos

Cada módulo de negocio se integra mediante los siguientes pasos:

1. Implementación dentro de `app/modules/` y definición de un `Blueprint`.
2. Registro del blueprint en `app/__init__.py`.
3. Implementación del endpoint de navegación acordado:

   | Módulo | Endpoint |
   |---|---|
   | Puntos de acopio | `puntos.listar` |
   | Materiales | `materiales.listar` |
   | Entregas | `entregas.listar` |
   | Retiros | `retiros.listar` |
   | Reportes | `reportes.index` |

4. Actualización de `NAVIGATION_ITEMS` en `app/main/navigation.py` cuando
   cambie el nombre del endpoint.
5. Extensión de `base.html` para mantener el layout compartido.
6. Aplicación de los permisos y respuestas de
   `docs/modulo-1/03-CONTRATO-AUTH-API.md` y del sistema visual de
   `docs/modulo-1/04-UI-UX-Y-DESIGN-SYSTEM.md`.

Los endpoints JSON protegidos requieren `Authorization: Bearer <JWT>`. El
inicio de sesión de la API es el único endpoint público. La navegación muestra
deshabilitados los módulos cuyos endpoints aún no están registrados.


## Módulo 2: Puntos de acopio y materiales

El sistema incluye administración web de los catálogos de puntos de acopio y tipos de materiales. Ambos módulos permiten listar, registrar, editar y eliminar registros. Las eliminaciones se realizan únicamente cuando no existen entregas asociadas; la base de datos conserva además las claves foráneas con `ON DELETE RESTRICT` como protección adicional.

- Puntos de acopio: `/puntos/`
- Tipos de materiales: `/materiales/`

Las vistas utilizan formularios y tablas de Bootstrap 5.3.3, validación de campos, mensajes flash y protección CSRF.
