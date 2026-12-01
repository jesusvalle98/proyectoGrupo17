# proyectoGrupo17

## Aplicación Flask

La aplicación se crea con `app.create_app(config=None)`. El entorno se selecciona
con `APP_ENV`: `development` (predeterminado), `test` o `production`.

### Configuración

| Variable | Uso |
|---|---|
| `APP_ENV` | Entorno de configuración: `development`, `test` o `production`. |
| `SECRET_KEY` | Clave de firma de Flask; obligatoria en producción. No se debe subir al repositorio. |
| `DATABASE_URL` | URL de conexión prevista para la configuración de base de datos. |
| `SESSION_COOKIE_SECURE` | Activa `Secure` en la cookie de sesión; por defecto está desactivado en desarrollo y activado en producción. Acepta `true`/`false`, `1`/`0`, `yes`/`no` y `on`/`off`. |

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

### Pruebas

```bash
python -m pip install -r requirements-dev.txt
python -m pytest
```
