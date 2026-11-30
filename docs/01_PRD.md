# 01 — PRD

## Producto

**Nombre:** Sistema de Gestión de Residuos Reciclables

**Objetivo:** Gestionar puntos de acopio, entregas de materiales, retiros y reportes operativos para conocer qué residuos se reciben, dónde están almacenados y cuándo salen.

**Usuarios:** operadores registrados y administradores de un municipio o organización de reciclaje.

## Problema

Hoy los registros de entregas, ubicaciones y retiros requieren una solución integrada. El sistema debe evitar inconsistencias como marcar una entrega como retirada sin asociarla a un retiro y permitir calcular inventario y resultados por material, punto y periodo.

## Alcance del MVP

### Incluido

- Inicio de sesión con roles `admin` y `operador`.
- Administración de puntos de acopio.
- Administración de tipos de material.
- Registro y consulta de entregas.
- Registro y consulta de retiros.
- Cambio de entregas de `almacenado` a `retirado`.
- Consulta de entregas pendientes y stock almacenado.
- Reportes por material, punto de acopio, responsable, estado y fecha.
- Validación de coherencia entre fecha de entrega y fecha de retiro.
- Datos semilla para demostración y pruebas.

### Excluido del MVP

- Aplicación móvil.
- Notificaciones por correo, SMS o WhatsApp.
- Integración con proveedores externos.
- Gestión avanzada de inventario por lote o ubicación física.
- Auditoría histórica completa más allá de los usuarios y relaciones existentes.
- Exportación automática de informes a PDF o Excel.
- Recuperación de contraseña.
- Funciones geoespaciales.

## Usuarios y permisos

| Función | Operador | Administrador |
|---|---:|---:|
| Iniciar sesión | Sí | Sí |
| Consultar entregas, retiros y reportes | Sí | Sí |
| Registrar entrega | Sí | Sí |
| Registrar retiro | Sí | Sí |
| Asociar entregas almacenadas a un retiro | Sí | Sí |
| Administrar puntos de acopio | No | Sí |
| Administrar tipos de material | No | Sí |
| Administrar usuarios | No | Sí |

## Requisitos funcionales

### RF-01 — Autenticación

- El usuario inicia sesión con email y contraseña.
- La contraseña se valida contra `password_hash`.
- Las sesiones deben reconocer el rol `admin` o `operador`.
- Las rutas administrativas deben rechazar accesos de operadores.

### RF-02 — Puntos de acopio

- Crear, listar, actualizar y consultar puntos de acopio.
- `nombre` y `direccion` son obligatorios.
- `nombre` debe ser único.

### RF-03 — Tipos de material

- Crear, listar, actualizar y consultar tipos de material.
- `nombre` es obligatorio y único.

### RF-04 — Entregas

- Registrar una entrega con fecha, responsable, peso, punto, material y usuario registrador.
- `peso_kg` debe ser mayor que cero.
- Estados permitidos: `almacenado` y `retirado`.
- Una entrega almacenada no puede tener `id_retiro`.
- Una entrega retirada debe tener `id_retiro`.
- Permitir filtrar entregas por responsable, peso mínimo, punto, material, estado y fechas.

### RF-05 — Retiros

- Registrar fecha, destino y usuario responsable.
- Consultar entregas asociadas a cada retiro.
- Impedir asociar una entrega cuando la fecha del retiro sea anterior a la fecha de entrega.
- Impedir eliminar entidades referenciadas por entregas o retiros.

### RF-06 — Inventario y operación

- Mostrar entregas pendientes de retiro.
- Calcular días de permanencia desde la fecha de entrega.
- Mostrar stock almacenado agrupado por punto y material.
- Actualizar el estado de una entrega a `retirado` al asociarla a un retiro.

### RF-07 — Reportes

- Total recolectado en un rango de fechas.
- Totales por material y punto de acopio.
- Cruce punto de acopio por material.
- Totales por responsable.
- Resumen por estado.
- Evolución mensual.
- Resumen por retiro.
- Validación de entregas cuya entrega sea posterior al retiro.

## Reglas de negocio

1. El peso se expresa en kilogramos con máximo dos decimales.
2. Una entrega retirada no puede quedar sin retiro.
3. Una entrega almacenada no puede tener retiro asignado.
4. La fecha de retiro no puede ser anterior a la fecha de entrega.
5. Los puntos, materiales, usuarios y retiros referenciados no pueden eliminarse si existen entregas asociadas.
6. Los nombres de puntos y materiales deben ser únicos.
7. Los roles disponibles son únicamente `admin` y `operador`.

## Requisitos no funcionales

- Motor objetivo: MySQL 8.0.16+ o MariaDB 10.2+.
- Codificación y colación: `utf8mb4` / `utf8mb4_unicode_ci`.
- Contraseñas almacenadas únicamente como hash; nunca en texto plano.
- Las operaciones sensibles deben usar autorización por rol.
- Las consultas deben preservar integridad referencial y validar entradas.
- Las funciones de reportes deben usar rangos de fecha inclusivos.
- La interfaz debe ser usable en escritorio y adaptable a dispositivos pequeños.
- Mensajes de error claros, sin exponer detalles internos o secretos.

## Criterios de éxito

- Se pueden crear y consultar todos los maestros y registros semilla.
- Se pueden registrar entregas válidas y rechazar pesos o estados inválidos.
- Se puede retirar material respetando las reglas de estado y fecha.
- Los reportes coinciden con las consultas definidas en `03_consultas.sql`.
- El stock almacenado excluye entregas retiradas.
- Las rutas administrativas quedan inaccesibles para operadores.
- El sistema puede ejecutarse desde una base creada con `01_schema.sql` y poblada con `02_seed.sql`.

## Supuestos técnicos

- Backend web: Flask.
- Autenticación: sesión o JWT según la implementación web/API definida en el diseño posterior.
- Base de datos: MySQL/MariaDB.
- Frontend: HTML/CSS/JavaScript servido por Flask.
- El diseño detallado y la API se resolverán en los siguientes artifacts.

## Métricas

- Número de entregas registradas.
- Kilogramos totales recolectados.
- Kilogramos almacenados.
- Kilogramos retirados.
- Entregas pendientes de retiro.
- Días promedio de permanencia en acopio.
