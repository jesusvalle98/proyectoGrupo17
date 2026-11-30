# 11 — Sprint Backlog 3

## Objetivo del sprint

Cerrar el producto con cobertura de pruebas, revisión de seguridad, despliegue reproducible y documentación operativa.

Duración sugerida: 2 semanas.

Definición de terminado:

- suite completa aprobada;
- reglas críticas verificadas sobre MySQL;
- vulnerabilidades conocidas mitigadas o registradas;
- despliegue reproducible desde una copia limpia;
- backup y restauración probados;
- documentación de entrega finalizada;
- los cinco integrantes del proyecto pueden integrar trabajo sin cambios secretos.

## Campos de issue

- `title`: una acción verificable.
- `body`: contexto y criterios.
- `labels`: área y prioridad.
- `milestone`: `Sprint 3`.
- `estimate`: horas aproximadas.
- `depends_on`: números creados previamente.

Formato sugerido:

```yaml
title: ""
body: ""
labels: []
milestone: "Sprint 3"
estimate: ""
depends_on: []
```

## SB3-01 — Definir fixtures MySQL del sistema

```yaml
title: "[Sprint 3] Preparar base reproducible de pruebas"
labels: ["type:test", "priority:P0", "area:quality"]
milestone: "Sprint 3"
estimate: "6h"
depends_on: ["SB1-02"]
```

### Criterios

- [ ] Recreación de base limpia para la suite.
- [ ] `01_schema.sql` y `02_seed.sql` aplicados en orden.
- [ ] Datos aislados entre pruebas.
- [ ] Limpieza o rollback garantizado.
- [ ] Fixture compatible con CI.

## SB3-02 — Crear pruebas de autenticación

```yaml
title: "[Sprint 3] Automatizar autenticación y autorización"
labels: ["type:test", "priority:P0", "area:auth"]
milestone: "Sprint 3"
estimate: "6h"
depends_on: ["SB1-04", "SB1-05", "SB3-01"]
```

### Criterios

- [ ] Login correcto para admin y operador.
- [ ] Contraseña inválida devuelve `401`.
- [ ] Usuario inexistente no revela su existencia.
- [ ] Logout elimina sesión.
- [ ] Operador recibe `403` en rutas administrativas.
- [ ] Sesión expira o falla de forma controlada.

## SB3-03 — Crear pruebas de entregas

```yaml
title: "[Sprint 3] Automatizar ciclo de entrega"
labels: ["type:test", "priority:P0", "area:entregas"]
milestone: "Sprint 3"
estimate: "8h"
depends_on: ["SB1-08", "SB1-09", "SB3-01"]
```

### Criterios

- [ ] Peso cero y negativo rechazados.
- [ ] Peso decimal con dos decimales aceptado.
- [ ] Punto y material inexistentes devuelven error.
- [ ] Estado almacenado exige retiro nulo.
- [ ] Usuario registrador sale de la sesión.
- [ ] Filtros y paginación funcionan.

## SB3-04 — Crear pruebas de retiros

```yaml
title: "[Sprint 3] Automatizar transacciones de retiro"
labels: ["type:test", "priority:P0", "area:retiros"]
milestone: "Sprint 3"
estimate: "8h"
depends_on: ["SB1-10", "SB3-01"]
```

### Criterios

- [ ] Entrega posterior al retiro rechazada.
- [ ] Entrega ya retirada devuelve conflicto.
- [ ] Fallo parcial revierte todo.
- [ ] Concurrencia no genera estados inconsistentes.
- [ ] Peso total coincide con entregas asociadas.
- [ ] Retiro queda asociado al usuario correcto.

## SB3-05 — Crear pruebas de reportes

```yaml
title: "[Sprint 3] Automatizar reportes contra consultas semilla"
labels: ["type:test", "priority:P0", "area:reportes"]
milestone: "Sprint 3"
estimate: "10h"
depends_on: ["SB2-05", "SB2-06", "SB2-07", "SB2-08", "SB2-09", "SB3-01"]
```

### Criterios

- [ ] Octubre coincide con `03_consultas.sql`.
- [ ] Totales por material coinciden.
- [ ] Totales por punto coinciden.
- [ ] Responsable y promedio coinciden.
- [ ] Evolución mensual coincide.
- [ ] Rangos inclusivos y sin datos probados.

## SB3-06 — Crear pruebas de integridad SQL

```yaml
title: "[Sprint 3] Validar restricciones físicas de base"
labels: ["type:test", "priority:P0", "area:database"]
milestone: "Sprint 3"
estimate: "8h"
depends_on: ["SB3-01"]
```

### Criterios

- [ ] Claves únicas impiden duplicados.
- [ ] Peso cero y negativo rechazados.
- [ ] Estado inválido rechazado.
- [ ] Estado/retiro incoherente rechazado.
- [ ] Eliminación referenciada rechazada.
- [ ] Carga semilla pasa todas las restricciones.

## SB3-07 — Revisar seguridad de sesiones y cookies

```yaml
title: "[Sprint 3] Endurecer sesiones y cookies"
labels: ["type:security", "priority:P0", "area:auth"]
milestone: "Sprint 3"
estimate: "6h"
depends_on: ["SB1-04", "SB1-05"]
```

### Criterios

- [ ] `HttpOnly`, `SameSite=Lax` y `Secure` en producción.
- [ ] Sesión se regenera después del login.
- [ ] Clave secreta proviene de entorno.
- [ ] Cookies y secretos no aparecen en logs.
- [ ] Logout invalida completamente la sesión.
- [ ] CSRF cubre formularios que modifican datos.

## SB3-08 — Revisar SQL y entrada del usuario

```yaml
title: "[Sprint 3] Verificar consultas preparadas y validación de entrada"
labels: ["type:security", "priority:P0", "area:backend"]
milestone: "Sprint 3"
estimate: "8h"
depends_on: ["SB1-03", "SB2-14"]
```

### Criterios

- [ ] No existe concatenación de SQL con entrada.
- [ ] JSON y formularios usan validación estricta.
- [ ] Parámetros y tamaños tienen límites.
- [ ] Errores no exponen SQL ni trazas.
- [ ] Filtros usan listas blancas de campos.
- [ ] Operaciones sensibles revalidan permisos.

## SB3-09 — Revisar logs y datos sensibles

```yaml
title: "[Sprint 3] Auditar logs y eliminación de datos sensibles"
labels: ["type:security", "priority:P0", "area:operations"]
milestone: "Sprint 3"
estimate: "5h"
depends_on: ["SB1-01", "SB1-04"]
```

### Criterios

- [ ] Contraseñas y hashes no aparecen en logs.
- [ ] Cookies y secretos no aparecen en logs.
- [ ] Payload completo no se registra por defecto.
- [ ] Acciones críticas quedan identificadas.
- [ ] Errores internos no exponen stack traces al usuario.

## SB3-10 — Ejecutar pruebas end-to-end

```yaml
title: "[Sprint 3] Probar flujos principales de extremo a extremo"
labels: ["type:test", "priority:P0", "area:e2e"]
milestone: "Sprint 3"
estimate: "10h"
depends_on: ["SB3-02", "SB3-03", "SB3-04", "SB3-05"]
```

### Criterios

- [ ] Login administrador.
- [ ] Crear punto y material.
- [ ] Registrar entrega almacenada.
- [ ] Crear retiro compatible.
- [ ] Stock y reportes reflejan el retiro.
- [ ] Operador no accede a administración.

## SB3-11 — Preparar configuración de producción

```yaml
title: "[Sprint 3] Crear configuración segura de despliegue"
labels: ["type:deploy", "priority:P0", "area:operations"]
milestone: "Sprint 3"
estimate: "6h"
depends_on: ["SB1-01", "SB1-02"]
```

### Criterios

- [ ] Variables obligatorias documentadas.
- [ ] `SECRET_KEY` proviene de secretos.
- [ ] `DATABASE_URL` proviene de entorno.
- [ ] Cookies Secure activadas.
- [ ] Servidor WSGI configurado.
- [ ] No hay secretos en archivos versionados.

## SB3-12 — Automatizar instalación limpia

```yaml
title: "[Sprint 3] Crear proceso reproducible de instalación"
labels: ["type:deploy", "priority:P0", "area:operations"]
milestone: "Sprint 3"
estimate: "8h"
depends_on: ["SB3-11"]
```

### Criterios

- [ ] Dependencias instalables desde manifiesto.
- [ ] Variables mínimas documentadas.
- [ ] Esquema se crea sin intervención manual.
- [ ] Seed opcional para demostración.
- [ ] Health check disponible.
- [ ] Instalación limpia probada.

## SB3-13 — Configurar backup y restauración

```yaml
title: "[Sprint 3] Probar backup y restauración"
labels: ["type:deploy", "priority:P0", "area:database"]
milestone: "Sprint 3"
estimate: "6h"
depends_on: ["SB3-11", "SB3-12"]
```

### Criterios

- [ ] Backup diario documentado.
- [ ] Backup previo a migraciones documentado.
- [ ] Restauración probada sobre copia.
- [ ] Integridad SQL revisada después de restaurar.
- [ ] Datos de prueba no quedan expuestos.

## SB3-14 — Realizar revisión final

```yaml
title: "[Sprint 3] Ejecutar revisión final de calidad"
labels: ["type:review", "priority:P0", "area:quality"]
milestone: "Sprint 3"
estimate: "8h"
depends_on: ["SB3-02", "SB3-03", "SB3-04", "SB3-05", "SB3-06", "SB3-07", "SB3-08", "SB3-09", "SB3-10"]
```

### Criterios

- [ ] Pruebas críticas aprobadas.
- [ ] No hay secretos versionados.
- [ ] No hay consultas SQL inseguras.
- [ ] Permisos revisados.
- [ ] UI sensible revisada.
- [ ] Cambios pendientes documentados.

## SB3-15 — Completar documentación de entrega

```yaml
title: "[Sprint 3] Preparar manual técnico y operativo"
labels: ["type:docs", "priority:P1", "area:documentation"]
milestone: "Sprint 3"
estimate: "6h"
depends_on: ["SB3-10", "SB3-12", "SB3-13", "SB3-14"]
```

### Criterios

- [ ] Instalación documentada.
- [ ] Variables documentadas.
- [ ] Backup y restauración documentados.
- [ ] Usuarios seed documentados.
- [ ] Comandos de prueba documentados.
- [ ] Limitaciones del MVP documentadas.

## Dependencias críticas

```text
SB3-01 ─┬─ SB3-02
        ├─ SB3-03
        ├─ SB3-04
        ├─ SB3-05
        └─ SB3-06

SB1-04/05 ─┬─ SB3-02
           └─ SB3-07

SB3-02/03/04/05 ── SB3-10
SB3-10/12/13/14 ── SB3-15

SB3-11 ── SB3-12 ── SB3-13
SB3-07/08/09/14 ── revisión final
```

## Distribución acordada entre los 5 integrantes del proyecto

| Integrante | Trabajo principal | Issues |
|---|---|---|
| Integrante 1 — Seguridad | Sesiones, cookies, SQL, logs y permisos | SB3-07, SB3-08, SB3-09 |
| Integrante 2 — Pruebas Backend | Autenticación, entregas, retiros e integridad SQL | SB3-01, SB3-02, SB3-03, SB3-04, SB3-06 |
| Integrante 3 — Pruebas Reportes e2e | Reportes semilla y flujos completos | SB3-05, SB3-10 |
| Integrante 4 — Despliegue | Configuración, instalación, backup y restauración | SB3-11, SB3-12, SB3-13 |
| Integrante 5 — Release QA | Revisión final y documentación de entrega | SB3-14, SB3-15 |

## Reglas de integración

1. Ningún issue puede cerrarse con una prueba omitida.
2. Ningún secreto puede quedar en código, logs o fixtures.
3. Toda corrección crítica requiere prueba de regresión.
4. Las restauraciones deben conservar integridad referencial.
5. El release usa una copia limpia de base y configuración.
6. El integrante 5 valida el cierre antes de marcar el sprint terminado.
