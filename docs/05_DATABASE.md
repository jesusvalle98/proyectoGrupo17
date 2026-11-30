# 05 — Database

## Motor

- Principal: MySQL 8.0.16+.
- Compatible: MariaDB 10.2+.
- Base: `reciclaje`.
- Charset: `utf8mb4`.
- Collation: `utf8mb4_unicode_ci`.

El archivo `01_schema.sql` es la definición física inicial. `02_seed.sql` contiene datos reproducibles y `03_consultas.sql` define resultados de aceptación.

## Modelo

```text
usuario 1 ──* retiro
usuario 1 ──* entrega
punto_acopio 1 ──* entrega
tipo_material 1 ──* entrega
retiro 1 ──* entrega
```

Una entrega pertenece siempre a un usuario registrador, un punto y un material. Puede pertenecer a un retiro o permanecer almacenada.

## Entidades

### `usuario`

| Campo | Tipo | Restricción |
|---|---|---|
| `id_usuario` | INT AI | PK |
| `nombre` | VARCHAR(100) | NOT NULL |
| `email` | VARCHAR(120) | NOT NULL, único |
| `password_hash` | VARCHAR(255) | NOT NULL |
| `rol` | VARCHAR(20) | NOT NULL, `admin` o `operador` |

Índices:

- PK `id_usuario`.
- Único `uq_usuario_email`.
- Check `ck_usuario_rol`.

Semántica:

- La contraseña nunca se almacena.
- El email se conserva en minúsculas o se normaliza antes de consultar.
- El usuario referenciado por una entrega o retiro no puede eliminarse.

### `punto_acopio`

| Campo | Tipo | Restricción |
|---|---|---|
| `id_punto` | INT AI | PK |
| `nombre` | VARCHAR(100) | NOT NULL, único |
| `direccion` | VARCHAR(200) | NOT NULL |

Índices:

- PK `id_punto`.
- Único `uq_punto_nombre`.

No eliminar un punto referenciado por entregas.

### `tipo_material`

| Campo | Tipo | Restricción |
|---|---|---|
| `id_tipo` | INT AI | PK |
| `nombre` | VARCHAR(50) | NOT NULL, único |

Índices:

- PK `id_tipo`.
- Único `uq_tipo_nombre`.

No eliminar un material referenciado por entregas.

### `retiro`

| Campo | Tipo | Restricción |
|---|---|---|
| `id_retiro` | INT AI | PK |
| `fecha_retiro` | DATE | NOT NULL |
| `destino` | VARCHAR(150) | NOT NULL |
| `id_usuario` | INT | NOT NULL, FK |

Relación:

- `id_usuario` referencia `usuario.id_usuario`.
- Actualización en cascada.
- Eliminación restringida.

Índice:

- `idx_retiro_fecha`.

### `entrega`

| Campo | Tipo | Restricción |
|---|---|---|
| `id_entrega` | INT AI | PK |
| `fecha` | DATE | NOT NULL |
| `responsable` | VARCHAR(100) | NOT NULL |
| `peso_kg` | DECIMAL(10,2) | NOT NULL, positivo |
| `estado` | VARCHAR(20) | NOT NULL, por defecto `almacenado` |
| `id_punto` | INT | NOT NULL, FK |
| `id_tipo` | INT | NOT NULL, FK |
| `id_retiro` | INT | NULL |
| `id_usuario` | INT | NOT NULL, FK |

Restricciones:

- Peso mayor que cero.
- Estado dentro de `almacenado` y `retirado`.
- `almacenado` exige `id_retiro IS NULL`.
- `retirado` exige `id_retiro NOT NULL`.
- Punto, material, retiro y usuario deben existir.

Índices:

- `idx_entrega_fecha`.
- `idx_entrega_estado`.
- Índices generados por claves foráneas.

## Relaciones

| FK | Origen | Destino | UPDATE | DELETE |
|---|---|---|---|---|
| retiro_usuario | `retiro.id_usuario` | `usuario.id_usuario` | CASCADE | RESTRICT |
| entrega_punto | `entrega.id_punto` | `punto_acopio.id_punto` | CASCADE | RESTRICT |
| entrega_tipo | `entrega.id_tipo` | `tipo_material.id_tipo` | CASCADE | RESTRICT |
| entrega_retiro | `entrega.id_retiro` | `retiro.id_retiro` | RESTRICT | RESTRICT |
| entrega_usuario | `entrega.id_usuario` | `usuario.id_usuario` | CASCADE | RESTRICT |

No usar cascada de eliminación sobre entregas ni retiros.

## Reglas de integridad

1. `peso_kg > 0`.
2. `estado` solo admite `almacenado` o `retirado`.
3. Estado almacenado y retiro nulo son una pareja obligatoria.
4. Estado retirado y retiro no nulo son una pareja obligatoria.
5. La fecha de retiro no puede ser anterior a la fecha de entrega.
6. Los nombres únicos se aplican en SQL y en el servicio.
7. Los usuarios tienen solo roles `admin` o `operador`.

La regla de fecha entre entrega y retiro requiere validación en aplicación y puede agregarse mediante trigger donde el motor lo permita. No reemplazarla por una regla puramente documental.

## Operaciones transaccionales

### Crear entrega almacenada

```sql
START TRANSACTION;

INSERT INTO entrega (
    fecha,
    responsable,
    peso_kg,
    estado,
    id_punto,
    id_tipo,
    id_retiro,
    id_usuario
) VALUES (?, ?, ?, 'almacenado', ?, ?, NULL, ?);

COMMIT;
```

### Retirar entregas

```sql
START TRANSACTION;

INSERT INTO retiro (fecha_retiro, destino, id_usuario)
VALUES (?, ?, ?);

-- La aplicación obtiene el ID generado.

UPDATE entrega
SET estado = 'retirado',
    id_retiro = ?
WHERE id_entrega = ?
  AND estado = 'almacenado';

COMMIT;
```

Antes de ejecutar:

- obtener entregas elegibles;
- bloquear las filas si existen concurrencia;
- validar fecha;
- validar que todas sigan almacenadas;
- confirmar una sola transacción.

No crear el retiro antes de validar todas las entregas; sin embargo, debe existir dentro de la transacción para que el rollback también revierta el retiro.

## Índices y consultas

Índices actuales:

| Índice | Tabla | Uso |
|---|---|---|
| `idx_entrega_fecha` | entrega | Rangos mensuales y periodos |
| `idx_entrega_estado` | entrega | Stock y resumen por estado |
| `idx_retiro_fecha` | retiro | Listado y resumen por fecha |

Las claves foráneas generan índices adicionales necesarios para joins.

Antes de nuevos índices evaluar:

- cardinalidad;
- frecuencia de consulta;
- costo de escritura;
- tamaño de tabla.

No duplicar índices cubiertos por claves únicas o foráneas.

## Consultas de reportes

Las consultas de aceptación se mantienen en `03_consultas.sql`.

Agregar repositories para:

- entregas con punto, material y usuario;
- entregas filtradas por responsable;
- entregas pesadas;
- agregados por responsable;
- agregados por material;
- agregados por punto;
- cruce punto/material;
- stock almacenado;
- entregas pendientes;
- entregas retiradas;
- resumen por retiro;
- rangos de fechas;
- evolución mensual.

Usar `SUM(DECIMAL)` y redondeo solo al presentar cuando sea necesario.

## Nombres y formatos

- Identificadores y tablas: español, snake_case.
- Tipos: `VARCHAR`, `DECIMAL`, `DATE`, `INT`.
- Fechas: `YYYY-MM-DD` en base y API.
- Pesos: `DECIMAL(10,2)`; nunca float.
- Moneda: no aplica.
- Nulos: solo `id_retiro` puede representar la ausencia por diseño.

## Seed

El seed debe ejecutarse sobre una base recreada.

Orden obligatorio:

1. Usuario.
2. Punto de acopio.
3. Tipo de material.
4. Retiro.
5. Entrega.

No usar IDs manuales en flujos de producción. Los IDs semilla sirven solo para reproducibilidad de demostración y pruebas.

## Migraciones

Para cambios posteriores:

- Migración hacia adelante completa.
- Backup previo.
- Script de reversión cuando sea seguro.
- Prueba sobre copia representativa.
- No eliminar columnas utilizadas por reportes.
- Cambios de restricción separados de cambios de datos.

La recreación inicial se ejecuta con:

```bash
mysql -u <usuario> -p < 01_schema.sql
mysql -u <usuario> -p reciclaje < 02_seed.sql
mysql -u <usuario> -p reciclaje < 03_consultas.sql
```

## Backups

- Backup diario para producción.
- Backup previo a migración.
- Restauración probada al menos antes de entrega final.
- Prueba de integridad tras restaurar.

## Criterios de aceptación

- El esquema se crea sin errores en MySQL o MariaDB compatible.
- Los datos semilla pasan todas las restricciones.
- Ninguna entrega almacenada tiene retiro.
- Ninguna entrega retirada carece de retiro.
- Ninguna entrega tiene fecha posterior al retiro.
- Las consultas semilla devuelven resultados coherentes.
- Las entidades referenciadas no pueden eliminarse.
- Los pesos negativos o cero son rechazados.
