# 09 — Sprint Backlog 1

## Objetivo del sprint

Entregar una base ejecutable con autenticación, maestros, registro y consulta de entregas, registro de retiro y stock pendiente.

Duración sugerida: 2 semanas.

Definición de terminado:

- código integrado en la rama principal;
- pruebas dirigidas aprobadas;
- migración y seed ejecutables;
- rutas protegidas por sesión y rol;
- criterios de aceptación comprobables;
- sin secretos ni contraseñas en logs.

## Campos de issue

Cada tarea siguiente puede convertirse directamente en una issue.

- `title`: una acción verificable.
- `body`: contexto y criterios.
- `labels`: área y prioridad.
- `milestone`: `Sprint 1`.
- `estimate`: horas aproximadas.
- `depends_on`: números creados previamente.

Formato de referencia:

```yaml
title: ""
body: ""
labels: []
milestone: "Sprint 1"
estimate: ""
depends_on: []
```

## SB1-01 — Crear estructura Flask

```yaml
title: "[Sprint 1] Crear estructura inicial de Flask"
labels: ["type:foundation", "priority:P0", "area:backend"]
milestone: "Sprint 1"
estimate: "4h"
depends_on: []
```

### Descripción

Crear application factory, configuración por entorno, blueprints mínimos y health check.

### Criterios

- [ ] `create_app(config=None)` disponible.
- [ ] Configuración development/test/production.
- [ ] `GET /health` responde `200`.
- [ ] Manejador central de errores.
- [ ] Variables de entorno documentadas.

## SB1-02 — Inicializar configuración de MySQL

```yaml
title: "[Sprint 1] Configurar conexión y ejecución del esquema MySQL"
labels: ["type:database", "priority:P0", "area:backend"]
milestone: "Sprint 1"
estimate: "4h"
depends_on: ["SB1-01"]
```

### Criterios

- [ ] `DATABASE_URL` configurable.
- [ ] Script crea `reciclaje`.
- [ ] `01_schema.sql` se aplica sin errores.
- [ ] `02_seed.sql` se aplica sin errores.
- [ ] Conexión falla con mensaje controlado.

## SB1-03 — Implementar modelos base

```yaml
title: "[Sprint 1] Implementar modelos y repositorios base"
labels: ["type:database", "priority:P0", "area:backend"]
milestone: "Sprint 1"
estimate: "6h"
depends_on: ["SB1-02"]
```

### Criterios

- [ ] Los cinco modelos coinciden con `01_schema.sql`.
- [ ] Relaciones por claves foráneas están configuradas.
- [ ] Fecha usa `date`.
- [ ] Peso usa decimal.
- [ ] Repositorios de lectura y escritura están separados.

## SB1-04 — Implementar login y logout

```yaml
title: "[Sprint 1] Implementar autenticación por sesión"
labels: ["type:feature", "priority:P0", "area:auth"]
milestone: "Sprint 1"
estimate: "6h"
depends_on: ["SB1-03"]
```

### Criterios

- [ ] Login valida email y contraseña.
- [ ] Hash scrypt se verifica con Werkzeug.
- [ ] Sesión fija mínimo usuario y rol.
- [ ] Logout elimina sesión.
- [ ] Cookies tienen flags seguros en producción.
- [ ] Credenciales inválidas usan `401` y mensaje genérico.

## SB1-05 — Crear decorador de autorización

```yaml
title: "[Sprint 1] Crear autorización por rol"
labels: ["type:security", "priority:P0", "area:auth"]
milestone: "Sprint 1"
estimate: "3h"
depends_on: ["SB1-04"]
```

### Criterios

- [ ] Sin sesión devuelve `401`.
- [ ] Operador en ruta admin devuelve `403`.
- [ ] Admin puede entrar.
- [ ] UI oculta opciones prohibidas.
- [ ] Autorización se verifica en servidor.

## SB1-06 — Crear servicios de maestros

```yaml
title: "[Sprint 1] Implementar puntos de acopio y tipos de material"
labels: ["type:feature", "priority:P0", "area:admin"]
milestone: "Sprint 1"
estimate: "8h"
depends_on: ["SB1-05"]
```

### Criterios

- [ ] Listado disponible para autenticados.
- [ ] Crear y editar solo admin.
- [ ] Nombres únicos validados.
- [ ] Dirección obligatoria.
- [ ] Eliminación referenciada responde `409`.
- [ ] Endpoints coinciden con `06_API_SPEC.md`.

## SB1-07 — Crear pantallas de navegación y login

```yaml
title: "[Sprint 1] Implementar navegación y login"
labels: ["type:frontend", "priority:P0", "area:ui"]
milestone: "Sprint 1"
estimate: "6h"
depends_on: ["SB1-04", "SB1-05"]
```

### Criterios

- [ ] Layout desktop y móvil.
- [ ] Navegación según rol.
- [ ] Logout visible.
- [ ] Estados carga/error.
- [ ] Estilos usan `02_DESIGN_SYSTEM.md`.

## SB1-08 — Implementar registro de entrega

```yaml
title: "[Sprint 1] Implementar registro de entrega"
labels: ["type:feature", "priority:P0", "area:entregas"]
milestone: "Sprint 1"
estimate: "8h"
depends_on: ["SB1-03", "SB1-05", "SB1-06"]
```

### Criterios

- [ ] Campos coinciden con la API.
- [ ] Peso positivo con dos decimales.
- [ ] Punto y material existen.
- [ ] Estado por defecto `almacenado`.
- [ ] Usuario registrador sale de sesión.
- [ ] No acepta `id_retiro` para estado almacenado.

## SB1-09 — Implementar listado y filtros de entregas

```yaml
title: "[Sprint 1] Implementar listado y filtros de entregas"
labels: ["type:feature", "priority:P0", "area:entregas"]
milestone: "Sprint 1"
estimate: "6h"
depends_on: ["SB1-08"]
```

### Criterios

- [ ] Paginación.
- [ ] Filtros compatibles con API.
- [ ] Detalle completo.
- [ ] Peso mínimo opcional.
- [ ] Estado vacío claro.
- [ ] Orden por fecha descendente.

## SB1-10 — Crear flujo de retiro

```yaml
title: "[Sprint 1] Crear retiro transaccional"
labels: ["type:feature", "priority:P0", "area:retiros"]
milestone: "Sprint 1"
estimate: "10h"
depends_on: ["SB1-08", "SB1-09"]
```

### Criterios

- [ ] Selecciona solo entregas almacenadas.
- [ ] Fecha retiro no puede ser anterior a entregas.
- [ ] Todas las entregas pasan a retiradas.
- [ ] Fallo revierte retiro y cambios.
- [ ] Concurrencia devuelve `409`.
- [ ] Resumen muestra cantidad y peso.

## SB1-11 — Mostrar stock pendiente

```yaml
title: "[Sprint 1] Mostrar stock pendiente por punto y material"
labels: ["type:feature", "priority:P0", "area:stock"]
milestone: "Sprint 1"
estimate: "6h"
depends_on: ["SB1-08", "SB1-10"]
```

### Criterios

- [ ] Solo entregas almacenadas.
- [ ] Días en acopio correctos.
- [ ] Agrupación por punto y material.
- [ ] Filtros punto y material.
- [ ] Pesos con dos decimales.

## SB1-12 — Crear pantallas de entregas y retiros

```yaml
title: "[Sprint 1] Crear UI de entregas, retiros y stock"
labels: ["type:frontend", "priority:P0", "area:ui"]
milestone: "Sprint 1"
estimate: "10h"
depends_on: ["SB1-07", "SB1-09", "SB1-10", "SB1-11"]
```

### Criterios

- [ ] Nueva entrega.
- [ ] Listado con filtros.
- [ ] Nuevo retiro con confirmación.
- [ ] Stock pendiente.
- [ ] Estados vacío, carga y error.
- [ ] Tablas responsive.

## SB1-13 — Pruebas de integridad y reportes mínimos

```yaml
title: "[Sprint 1] Automatizar pruebas críticas del sprint"
labels: ["type:test", "priority:P0", "area:quality"]
milestone: "Sprint 1"
estimate: "8h"
depends_on: ["SB1-04", "SB1-08", "SB1-10", "SB1-11"]
```

### Criterios

- [ ] Peso inválido rechazado.
- [ ] Estado/retiro inconsistente rechazado.
- [ ] Fecha inválida rechazada.
- [ ] Operador no accede a administración.
- [ ] Retiro usa transacción.
- [ ] Stock coincide con seed.

## SB1-14 — Documentar ejecución local

```yaml
title: "[Sprint 1] Documentar ejecución local"
labels: ["type:docs", "priority:P1", "area:operations"]
milestone: "Sprint 1"
estimate: "3h"
depends_on: ["SB1-02", "SB1-07", "SB1-12"]
```

### Criterios

- [ ] Dependencias instalables.
- [ ] Base creada y poblada.
- [ ] Usuario seed documentado.
- [ ] Comandos de pruebas.
- [ ] Sin credenciales reales.

## Dependencias críticas

```text
SB1-01
└── SB1-02
    └── SB1-03
        ├── SB1-04
        │   └── SB1-05
        │       ├── SB1-06
        │       └── SB1-07
        ├── SB1-08
        │   └── SB1-09
        │       └── SB1-12
        └── SB1-10
            └── SB1-11
                └── SB1-12
```

Las tareas pueden comenzar en paralelo después de resolver sus dependencias declaradas.

## Distribución acordada entre los 5 integrantes del proyecto

| Integrante | Trabajo principal | Issues |
|---|---|---|
| Integrante 1 — Backend Fundación | Flask, configuración y base técnica | SB1-01, SB1-02, SB1-03 |
| Integrante 2 — Auth y Seguridad | Login, sesión, roles y pruebas de autorización | SB1-04, SB1-05 |
| Integrante 3 — Datos y Operación | Maestros, entregas, retiros y stock | SB1-06, SB1-08, SB1-09, SB1-10, SB1-11 |
| Integrante 4 — Frontend | Navegación, formularios, tablas y estados | SB1-07, SB1-12 |
| Integrante 5 — Calidad y Entrega | Pruebas, validación end-to-end y ejecución local | SB1-13, SB1-14 |

### Reglas de integración

1. Cada integrante abre rama por issue.
2. Los cambios de API se coordinan con `06_API_SPEC.md`.
3. Los cambios de base se coordinan con `05_DATABASE.md`.
4. El integrante 5 valida la integración antes de marcar terminado.
5. Ningún integrante modifica datos seed sin issue y prueba asociada.
6. Los conflictos se resuelven antes de fusionar con una issue más grande.
