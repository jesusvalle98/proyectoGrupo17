# Módulo 2: estándares y pruebas

## Estándares

- Mantener anotaciones de tipos y estilo compatible con Ruff.
- Las rutas no contienen consultas SQL ni reglas de persistencia.
- Los servicios usan SQLAlchemy ORM y consultas parametrizadas.
- No concatenar entradas del usuario en SQL.
- No capturar errores para continuar con una transacción fallida: ejecutar `rollback()`.
- No exponer trazas, SQL ni detalles internos en mensajes al usuario.
- Los formularios que modifican estado requieren POST y CSRF.
- No cambiar el esquema SQL ni ejecutar `create_all()` desde el módulo.
- Todas las plantillas extienden `base.html` y respetan `docs/modulo-1/04-UI-UX-Y-DESIGN-SYSTEM.md`.

## Pruebas mínimas

1. Admin puede registrar, listar, editar y eliminar un punto sin entregas.
2. Admin puede registrar, listar, editar y eliminar un material sin entregas.
3. No se aceptan nombres ni campos obligatorios vacíos.
4. No se aceptan valores que excedan las longitudes definidas.
5. No se permiten nombres duplicados.
6. Un punto con entregas no puede eliminarse.
7. Un material con entregas no puede eliminarse.
8. Operador puede consultar listados.
9. Operador recibe `403` al intentar alta, edición o eliminación.
10. Las páginas redirigen al login cuando no existe sesión.
11. Las operaciones POST sin CSRF válido se rechazan.
12. Un ID inexistente devuelve `404`.

## Ejecución

```bash
python -m pytest tests/test_catalogos.py
python -m pytest
python -m ruff check .
python -m ruff format --check .
```

Las pruebas de catálogo usan SQLite en memoria a través de las fixtures comunes; las pruebas de integración del esquema MySQL/MariaDB se configuran por separado mediante `TEST_DATABASE_URL`.
