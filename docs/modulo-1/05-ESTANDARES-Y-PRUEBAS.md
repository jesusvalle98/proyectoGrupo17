# Módulo 1: estándares y pruebas

## Estándares

- Python 3.12 o superior.
- Ruff para lint y formato; longitud máxima de línea: 100 caracteres.
- pytest para pruebas.
- Nombres de variables y funciones en `snake_case`; clases en `PascalCase`.
- Añadir anotaciones de tipo a funciones y métodos.
- Rutas delgadas; lógica de autenticación y permisos en servicios.
- ORM SQLAlchemy para usuarios; consultas SQL con parámetros enlazados.
- No capturar excepciones genéricas para ocultar errores.
- No incluir secretos ni datos personales en logs o repositorio.
- Mantener `01_schema.sql` como fuente de verdad; los cambios requieren una
  migración versionada.

`pyproject.toml` incluye:

```toml
[tool.ruff]
target-version = "py312"
line-length = 100

[tool.ruff.lint]
select = ["E", "F", "I", "UP", "B"]
```

Comandos de validación:

```bash
ruff check .
ruff format --check .
pytest
```

## Pruebas automáticas

Las pruebas usan `create_app` con `TESTING=True` y SQLite en memoria. Las
pruebas de compatibilidad de esquema usan MySQL/MariaDB aislado mediante
`TEST_DATABASE_URL`; nunca se conectan a producción.

Casos requeridos:

- La factory carga configuración de pruebas.
- La aplicación rechaza configuración obligatoria ausente fuera de pruebas.
- Login correcto crea sesión; credenciales incorrectas devuelven un error
  genérico.
- Logout cierra sesión y bloquea la siguiente solicitud privada.
- Rutas HTML redirigen a login si no hay sesión.
- API devuelve `401` sin JWT y acepta JWT válido.
- JWT expirado, inválido o asociado a un usuario inexistente devuelve `401`.
- Un operador recibe `403` en rutas admin; admin obtiene acceso.
- Admin lista usuarios y cambia roles; operador recibe `403`.
- El sistema rechaza dejar cero administradores, incluso ante cambios
  concurrentes.
- CSRF inválido rechaza login y logout web.
- Cada página privada renderizada incluye JWT y la cabecera `Cache-Control:
  no-store`.
- Ninguna respuesta de usuario incluye `password_hash`.
- El dashboard muestra únicamente módulos registrados.
- La navegación incluye Usuarios solo para admin y muestra deshabilitados los
  módulos que aún no estén registrados.

## Definition of done

- Se cumplen todos los criterios de
  [`01-ALCANCE-Y-ACEPTACION.md`](01-ALCANCE-Y-ACEPTACION.md).
- [`../../README.md`](../../README.md) contiene instrucciones verificadas para
  configurar y ejecutar el proyecto desde un clon limpio, además de la guía de
  integración de módulos.
- `ruff check .`, `ruff format --check .` y `pytest` terminan correctamente.
- La interfaz funciona en móvil y escritorio.
- Los blueprints de los demás módulos pueden registrarse y reutilizar
  autenticación, permisos y `base.html`.
- Los cambios de rutas o contratos se reflejan en esta documentación.
