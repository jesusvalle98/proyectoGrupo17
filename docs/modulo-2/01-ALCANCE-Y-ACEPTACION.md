# Módulo 2: alcance y aceptación

## Objetivo

Implementar la administración de los catálogos de puntos de acopio y tipos de materiales del Sistema de Gestión de Residuos Reciclables, reutilizando la infraestructura, autenticación, navegación, base de datos y sistema visual definidos por el Módulo 1.

## Incluido

- Consultar el listado de puntos de acopio.
- Registrar, editar y eliminar puntos de acopio.
- Consultar el listado de tipos de materiales.
- Registrar, editar y eliminar tipos de materiales.
- Impedir la eliminación de puntos o materiales que tengan entregas relacionadas.
- Validar campos obligatorios, longitudes y nombres únicos.
- Presentar formularios, tablas, mensajes y confirmaciones con Bootstrap 5.3.3 y el sistema visual del Módulo 1.
- Aplicar autorización por rol: `admin` administra; `operador` consulta.
- Incorporar pruebas automatizadas para operaciones y restricciones.

## Fuera de alcance

- Registrar o editar entregas y retiros; corresponden a sus módulos respectivos.
- Control de existencias, pesajes o movimientos de inventario.
- Eliminación en cascada de entregas o modificación del esquema SQL.
- Alta de usuarios o cambios de roles.

## Reglas de negocio

1. El nombre del punto de acopio es obligatorio, único y admite hasta 100 caracteres.
2. La dirección del punto de acopio es obligatoria y admite hasta 200 caracteres.
3. El nombre del tipo de material es obligatorio, único y admite hasta 50 caracteres.
4. Un punto de acopio no puede eliminarse si existe al menos una entrega que lo referencia.
5. Un tipo de material no puede eliminarse si existe al menos una entrega que lo referencia.
6. La edición no modifica las entregas históricas asociadas: solo actualiza los datos del catálogo.
7. Las restricciones de clave foránea `RESTRICT` de la base de datos se conservan como última barrera de integridad.

## Contrato de roles

| Operación | `admin` | `operador` |
|---|---:|---:|
| Listar puntos | Sí | Sí |
| Registrar, editar o eliminar puntos | Sí | No |
| Listar materiales | Sí | Sí |
| Registrar, editar o eliminar materiales | Sí | No |

La autorización se valida en el servidor. Ocultar botones no sustituye la comprobación de permisos en las rutas.

## Criterios de aceptación

1. Los listados requieren sesión y muestran los registros ordenados por nombre.
2. Admin puede crear, editar y eliminar puntos y materiales.
3. Operador puede consultar ambos listados, pero recibe `403` al acceder a formularios o acciones de escritura.
4. Los formularios validan campos obligatorios y longitudes máximas.
5. Los nombres duplicados producen un mensaje comprensible sin mostrar errores SQL.
6. La eliminación de registros referenciados se rechaza y muestra un mensaje informativo.
7. Toda operación web que cambia estado usa POST y protección CSRF.
8. Las vistas extienden `base.html` y respetan el sistema visual del Módulo 1.
9. El módulo no ejecuta `create_all()`, `DROP`, migraciones ni cambios de esquema al iniciar.
10. Las pruebas cubren CRUD, duplicados, permisos y restricciones referenciales.
