# 10 — Sprint Backlog 2

## Objetivo del sprint

Completar la gestión administrativa, los reportes operativos y el diseño responsivo sobre la base entregada en el Sprint 1.

Duración sugerida: 2 semanas.

Definición de terminado:

- funcionalidades integradas en la rama principal;
- pruebas dirigidas aprobadas;
- operaciones administrativas protegidas por rol;
- reportes validados contra `03_consultas.sql`;
- navegación verificada en escritorio y móvil;
- sin conflictos pendientes ni datos semilla modificados sin justificación.

## Campos de issue

- `title`: una acción verificable.
- `body`: contexto y criterios.
- `labels`: área y prioridad.
- `milestone`: `Sprint 2`.
- `estimate`: horas aproximadas.
- `depends_on`: números creados previamente.

Formato sugerido:

```yaml
title: ""
body: ""
labels: []
milestone: "Sprint 2"
estimate: ""
depends_on: []
```

## SB2-01 — Completar gestión de usuarios

```yaml
title: "[Sprint 2] Implementar gestión administrativa de usuarios"
labels: ["type:feature", "priority:P0", "area:admin"]
milestone: "Sprint 2"
estimate: "8h"
depends_on: ["SB1-04", "SB1-05"]
```

### Criterios

- [ ] Solo administradores acceden al módulo.
- [ ] Crear usuario con nombre, email, contraseña inicial y rol.
- [ ] Contraseña se almacena únicamente como hash.
- [ ] Email válido y único.
- [ ] Listado no incluye hashes ni contraseñas.
- [ ] Roles limitados a `admin` y `operador`.

## SB2-02 — Crear edición de usuarios

```yaml
title: "[Sprint 2] Permitir editar usuarios sin exponer credenciales"
labels: ["type:feature", "priority:P1", "area:admin"]
milestone: "Sprint 2"
estimate: "5h"
depends_on: ["SB2-01"]
```

### Criterios

- [ ] Editar nombre, email y rol.
- [ ] Email único al actualizar.
- [ ] No aceptar hash o contraseña en texto plano desde la API.
- [ ] No permitir autoeliminación o cambio que deje el sistema sin usuarios.
- [ ] Cambios quedan registrados en logs sin datos sensibles.

## SB2-03 — Completar administración de puntos

```yaml
title: "[Sprint 2] Completar CRUD de puntos de acopio"
labels: ["type:feature", "priority:P0", "area:admin"]
milestone: "Sprint 2"
estimate: "5h"
depends_on: ["SB1-06"]
```

### Criterios

- [ ] Crear, listar, editar y consultar.
- [ ] Nombre y dirección obligatorios.
- [ ] Nombre único.
- [ ] Eliminación de punto referenciado responde `409`.
- [ ] Mensaje explica que existen entregas asociadas.

## SB2-04 — Completar administración de materiales

```yaml
title: "[Sprint 2] Completar CRUD de tipos de material"
labels: ["type:feature", "priority:P0", "area:admin"]
milestone: "Sprint 2"
estimate: "4h"
depends_on: ["SB1-06"]
```

### Criterios

- [ ] Crear, listar, editar y consultar.
- [ ] Nombre obligatorio y único.
- [ ] Eliminación de material referenciado responde `409`.
- [ ] Mantiene compatibilidad con datos semilla.

## SB2-05 — Implementar reporte por periodo

```yaml
title: "[Sprint 2] Implementar reporte de total por periodo"
labels: ["type:feature", "priority:P0", "area:reportes"]
milestone: "Sprint 2"
estimate: "5h"
depends_on: ["SB1-08", "SB1-09"]
```

### Criterios

- [ ] Fechas inicio y fin inclusivas.
- [ ] Retorna cantidad de entregas y total kg.
- [ ] Fecha inicio posterior a fin responde `422`.
- [ ] Octubre 2026 coincide con `03_consultas.sql`.
- [ ] Sin datos retorna cero y lista vacía donde corresponda.

## SB2-06 — Implementar reporte por material

```yaml
title: "[Sprint 2] Implementar reporte agrupado por material"
labels: ["type:feature", "priority:P0", "area:reportes"]
milestone: "Sprint 2"
estimate: "5h"
depends_on: ["SB2-05"]
```

### Criterios

- [ ] Incluye nombre, cantidad y kilogramos.
- [ ] Permite rango de fechas.
- [ ] Permite estado opcional.
- [ ] Orden determinista por kilogramos descendentes.
- [ ] Totales coinciden con datos semilla.

## SB2-07 — Implementar reporte por punto

```yaml
title: "[Sprint 2] Implementar reporte agrupado por punto"
labels: ["type:feature", "priority:P0", "area:reportes"]
milestone: "Sprint 2"
estimate: "5h"
depends_on: ["SB2-05"]
```

### Criterios

- [ ] Incluye nombre, cantidad y kilogramos.
- [ ] Permite rango de fechas.
- [ ] Permite material opcional.
- [ ] Incluye cruce punto/material cuando se solicite.
- [ ] Totales coinciden con datos semilla.

## SB2-08 — Implementar reportes por responsable y estado

```yaml
title: "[Sprint 2] Implementar reportes por responsable y estado"
labels: ["type:feature", "priority:P1", "area:reportes"]
milestone: "Sprint 2"
estimate: "6h"
depends_on: ["SB2-05"]
```

### Criterios

- [ ] Responsable incluye cantidad, suma y promedio.
- [ ] Estado incluye `almacenado` y `retirado`.
- [ ] Pesos usan dos decimales.
- [ ] Rangos aplican de forma inclusiva.
- [ ] Resultados coinciden con `03_consultas.sql`.

## SB2-09 — Implementar evolución mensual

```yaml
title: "[Sprint 2] Implementar evolución mensual"
labels: ["type:feature", "priority:P1", "area:reportes"]
milestone: "Sprint 2"
estimate: "5h"
depends_on: ["SB2-05"]
```

### Criterios

- [ ] Agrupa por `YYYY-MM`.
- [ ] Incluye cantidad y kilogramos.
- [ ] Permite rango opcional.
- [ ] Orden cronológico.
- [ ] Septiembre-noviembre coincide con el seed.

## SB2-10 — Crear pantalla de reportes

```yaml
title: "[Sprint 2] Crear panel único de reportes"
labels: ["type:frontend", "priority:P0", "area:reportes"]
milestone: "Sprint 2"
estimate: "10h"
depends_on: ["SB2-05", "SB2-06", "SB2-07", "SB2-08", "SB2-09"]
```

### Criterios

- [ ] Filtros comunes visibles.
- [ ] Resumen agregado arriba del detalle.
- [ ] Reporte por material, punto, responsable, estado y mes.
- [ ] Estado vacío específico.
- [ ] Tabla responsive.
- [ ] Sin gráficos obligatorios en el MVP.

## SB2-11 — Crear pantallas administrativas

```yaml
title: "[Sprint 2] Crear interfaces de usuarios y maestros"
labels: ["type:frontend", "priority:P0", "area:admin"]
milestone: "Sprint 2"
estimate: "8h"
depends_on: ["SB2-01", "SB2-02", "SB2-03", "SB2-04"]
```

### Criterios

- [ ] Formularios para usuarios, puntos y materiales.
- [ ] Validación visual asociada a campos.
- [ ] Confirmación antes de cambios críticos.
- [ ] Bloqueo de eliminación referenciada.
- [ ] Solo administradores ven enlaces administrativos.

## SB2-12 — Pulir responsive y accesibilidad

```yaml
title: "[Sprint 2] Completar responsive y accesibilidad clave"
labels: ["type:ui", "priority:P0", "area:frontend"]
milestone: "Sprint 2"
estimate: "10h"
depends_on: ["SB1-12", "SB2-10", "SB2-11"]
```

### Criterios

- [ ] Breakpoints `<768`, `768–1023` y `>=1024`.
- [ ] Navegación móvil operable con teclado.
- [ ] Formularios a una columna en móvil.
- [ ] Tablas accesibles o vistas tipo tarjeta.
- [ ] Foco visible y contraste WCAG AA.
- [ ] Errores asociados con `aria-describedby`.

## SB2-13 — Automatizar pruebas de administración y reportes

```yaml
title: "[Sprint 2] Crear pruebas de usuarios y reportes"
labels: ["type:test", "priority:P0", "area:quality"]
milestone: "Sprint 2"
estimate: "10h"
depends_on: ["SB2-01", "SB2-05", "SB2-06", "SB2-07", "SB2-08", "SB2-09"]
```

### Criterios

- [ ] Operador no administra usuarios.
- [ ] Email duplicado rechazado.
- [ ] Hash nunca aparece en respuestas.
- [ ] Eliminación referenciada rechazada.
- [ ] Reportes coinciden con datos semilla.
- [ ] Rangos inválidos rechazados.

## SB2-14 — Revisar contrato API completo

```yaml
title: "[Sprint 2] Validar contrato API de administración y reportes"
labels: ["type:api", "priority:P1", "area:backend"]
milestone: "Sprint 2"
estimate: "6h"
depends_on: ["SB2-01", "SB2-05", "SB2-10"]
```

### Criterios

- [ ] Respuestas usan formato definido en `06_API_SPEC.md`.
- [ ] Códigos HTTP del catálogo aplican.
- [ ] Errores no exponen SQL ni stack traces.
- [ ] Campos JSON usan nombres públicos definidos.
- [ ] Paginación y filtros funcionan.

## SB2-15 — Completar documentación funcional

```yaml
title: "[Sprint 2] Actualizar documentación de usuarios y reportes"
labels: ["type:docs", "priority:P1", "area:documentation"]
milestone: "Sprint 2"
estimate: "4h"
depends_on: ["SB2-01", "SB2-10", "SB2-11"]
```

### Criterios

- [ ] Usuarios seed y roles documentados.
- [ ] Flujo de reporte documentado.
- [ ] Permisos actualizados.
- [ ] Ejemplos API verificables.
- [ ] Sin contraseñas fuera de datos de prueba.

## Dependencias críticas

```text
SB1-04 ─┬─ SB2-01 ─┬─ SB2-02
        └─ SB1-05 ┘  └─ SB2-11

SB1-06 ─┬─ SB2-03
        └─ SB2-04

SB1-08 ─┬─ SB2-05
SB1-09 ─┘    ├─ SB2-06
             ├─ SB2-07
             ├─ SB2-08
             ├─ SB2-09
             └─ SB2-10

SB2-10 ─┬─ SB2-12
SB2-11 ─┘

SB2-13 requiere la integración de SB2-01 y reportes
SB2-14 valida contratos públicos
SB2-15 documenta el resultado integrado
```

## Distribución acordada entre los 5 integrantes del proyecto

| Integrante | Trabajo principal | Issues |
|---|---|---|
| Integrante 1 — Admin | Usuarios, puntos y materiales | SB2-01, SB2-02, SB2-03, SB2-04 |
| Integrante 2 — Reportes Backend | Periodo, agregados, responsables y evolución | SB2-05, SB2-06, SB2-07, SB2-08, SB2-09 |
| Integrante 3 — API y Contratos | Validación API, permisos y manejo de errores | SB2-14 |
| Integrante 4 — Frontend | Reportes, administración, responsive y accesibilidad | SB2-10, SB2-11, SB2-12 |
| Integrante 5 — Calidad | Pruebas, datos semilla y documentación funcional | SB2-13, SB2-15 |

## Reglas de integración

1. Ningún integrante abre rutas administrativas sin autorización servidor.
2. Ningún reporte se publica sin validación contra `03_consultas.sql`.
3. Los cambios visuales siguen `02_DESIGN_SYSTEM.md`.
4. Los contratos siguen `06_API_SPEC.md`.
5. Los reportes usan rangos inclusivos y parámetros preparados.
6. El integrante 5 valida integración antes de marcar terminado.
