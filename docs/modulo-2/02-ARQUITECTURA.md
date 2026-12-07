# Módulo 2: arquitectura

## Stack

Se reutiliza el stack definido por el Módulo 1: Python 3.12+, Flask, Flask-SQLAlchemy, SQLAlchemy 2, PyMySQL, Flask-Login, Flask-WTF/CSRF, Jinja2, Bootstrap 5.3.3, Inter, Lucide Icons y pytest.

## Estructura

```text
app/
  puntos/
    __init__.py
    routes.py
    service.py
  materiales/
    __init__.py
    routes.py
    service.py
  templates/
    puntos/
      listar.html
      formulario.html
    materiales/
      listar.html
      formulario.html
  models.py
  main/navigation.py
  __init__.py

docs/modulo-2/
  01-ALCANCE-Y-ACEPTACION.md
  02-ARQUITECTURA.md
  03-CONTRATO-CRUD.md
  04-UI-UX.md
  05-ESTANDARES-Y-PRUEBAS.md

tests/
  test_catalogos.py
```

## Límites de responsabilidad

- **Blueprints:** reciben solicitudes HTTP, exigen sesión y rol, validan formato básico, invocan servicios y preparan respuestas HTML.
- **Servicios:** encapsulan consultas, persistencia, detección de duplicados y reglas para impedir eliminaciones con entregas relacionadas.
- **Modelos:** mapean las tablas existentes `punto_acopio`, `tipo_material` y sus relaciones con `entrega`.
- **Plantillas:** extienden `base.html`; no duplican la estructura general, navegación ni bibliotecas.
- **Base de datos:** el esquema `bd/01_schema.sql` es la fuente de verdad. El módulo no crea ni altera tablas.

## Modelos y relaciones

- `PuntoAcopio` mapea `punto_acopio(id_punto, nombre, direccion)`.
- `TipoMaterial` mapea `tipo_material(id_tipo, nombre)`.
- `Entrega.id_punto` referencia `punto_acopio.id_punto` con restricción de borrado restrictiva.
- `Entrega.id_tipo` referencia `tipo_material.id_tipo` con restricción de borrado restrictiva.
- Las relaciones ORM `PuntoAcopio.entregas` y `TipoMaterial.entregas` usan `back_populates`.

## Integración

`create_app()` registra `puntos_bp` y `materiales_bp`. La navegación central del Módulo 1 ya define los endpoints `puntos.listar` y `materiales.listar`; al registrar los blueprints, ambos enlaces quedan habilitados automáticamente.

No se crea una instancia Flask adicional ni se modifica `base.html`. Las páginas heredan el menú, topbar, usuario, rol, mensajes flash y estilos globales.

## Seguridad e integridad

- Todas las rutas requieren `login_required`.
- Las rutas de escritura requieren rol `admin` y responden `403` para `operador`.
- Formularios y acciones POST incluyen CSRF.
- La capa de servicio verifica si existen entregas antes de borrar.
- La clave foránea de la base de datos protege también frente a inserciones concurrentes.
- Las excepciones de integridad se traducen a errores de dominio; no se exponen mensajes SQL.
