# 03 — UI/UX Design Spec

## Objetivo

Definir la experiencia mínima del sistema para que backend, frontend y pruebas compartan la misma estructura de navegación y comportamiento.

## Arquitectura de información

```text
Inicio
├── Entregas
│   ├── Listado
│   ├── Nueva entrega
│   ├── Detalle
│   └── Asociar retiro
├── Retiros
│   ├── Listado
│   └── Nuevo retiro
├── Stock
│   ├── Pendientes de retiro
│   └── Stock por punto y material
├── Reportes
│   ├── Por periodo
│   ├── Por material
│   ├── Por punto
│   └── Por responsable
└── Administración (solo admin)
    ├── Usuarios
    ├── Puntos de acopio
    └── Tipos de material
```

## Navegación

### Escritorio

- Barra lateral fija de 240 px.
- Cabecera superior con nombre de usuario y botón de salir.
- Página activa resaltada con fondo primario suave.
- Administración visible únicamente para administradores.

### Móvil

- Barra superior con nombre del producto y botón de menú.
- Menú como panel lateral temporal.
- Formularios a una columna.
- Tablas prioritarias con desplazamiento horizontal limitado o vista tipo tarjeta.

## Rutas de UI

| Ruta sugerida | Pantalla | Acceso |
|---|---|---|
| `/login` | Inicio de sesión | Público |
| `/` | Resumen operativo | Autenticado |
| `/entregas` | Listado de entregas | Autenticado |
| `/entregas/nueva` | Registro de entrega | Autenticado |
| `/entregas/<id>` | Detalle de entrega | Autenticado |
| `/retiros` | Listado de retiros | Autenticado |
| `/retiros/nuevo` | Registro de retiro | Autenticado |
| `/stock` | Stock pendiente y almacenado | Autenticado |
| `/reportes` | Reportes generales | Autenticado |
| `/admin/usuarios` | Administración de usuarios | Admin |
| `/admin/puntos-acopio` | Administración de puntos | Admin |
| `/admin/tipos-material` | Administración de materiales | Admin |

Las rutas finales deben coincidir con la API y el framework seleccionado.

## Pantalla de inicio de sesión

### Contenido

- Nombre del sistema.
- Campo email.
- Campo contraseña.
- Botón iniciar sesión.
- Mensaje genérico ante credenciales inválidas.

### Comportamiento

- Email normalizado antes de buscar.
- Contraseña obligatoria.
- Mostrar error debajo de los campos cuando corresponda.
- No mostrar si el email existe por separado.
- Tras iniciar sesión, navegar al resumen.

### Estados

- Cargando: deshabilitar botón y mostrar “Ingresando”.
- Error: “Email o contraseña incorrectos”.
- Sesión vencida: volver a `/login` y conservar un mensaje neutral.

## Resumen operativo

### Indicadores

- Entregas registradas.
- Kilogramos recolectados.
- Kilogramos almacenados.
- Kilogramos retirados.
- Entregas pendientes.

### Contenido adicional

- Últimas entregas.
- Stock por punto.
- Acción principal: nueva entrega.
- Acción secundaria: nuevo retiro.

La comparación de periodos no forma parte del MVP.

## Pantalla de entregas

### Encabezado

- Título “Entregas”.
- Botón “Nueva entrega”.

### Filtros

- Responsable.
- Punto de acopio.
- Tipo de material.
- Estado.
- Fecha inicio.
- Fecha fin.
- Peso mínimo opcional.

### Tabla

Columnas:

1. Fecha.
2. Responsable.
3. Material.
4. Punto.
5. Peso.
6. Estado.
7. Acciones.

Acciones:

- Ver detalle.
- Asociar retiro si el estado es `almacenado`.

No permitir editar el retiro asociado desde esta pantalla.

### Estado vacío

“No hay entregas que coincidan con los filtros. Modifique los criterios o registre una entrega.”

## Registro de entrega

### Campos

| Campo | Validación |
|---|---|
| Fecha | Obligatoria y válida |
| Responsable | Texto obligatorio, máximo 100 caracteres |
| Peso | Número mayor que cero, máximo dos decimales |
| Punto | Lista obligatoria |
| Material | Lista obligatoria |
| Estado | `almacenado` por defecto |
| Retiro | Obligatorio solo si estado es `retirado` |

### Flujo

1. Completar datos.
2. Seleccionar punto y material.
3. Enviar.
4. Validar servidor y mostrar errores.
5. Confirmar registro.
6. Navegar al detalle o al listado.

Si una entrega nueva se marca `retirado`, el retiro seleccionado debe tener fecha igual o posterior a la entrega.

## Detalle de entrega

Mostrar:

- Identificador.
- Fecha y responsable.
- Peso.
- Punto y material.
- Estado.
- Usuario que registró.
- Retiro asociado y destino, si existe.

Para entregas almacenadas, mostrar botón “Asociar a retiro”. Para retiradas, mostrar el retiro sin permitir cambiar el estado desde el detalle.

## Pantalla de retiros

### Tabla

- Identificador.
- Fecha.
- Destino.
- Usuario responsable.
- Cantidad de entregas.
- Peso total.

Acciones: ver detalle.

### Nuevo retiro

Campos:

- Fecha.
- Destino.
- Usuario responsable, obtenido de la sesión o seleccionado según permisos.
- Entregas elegibles.

Una entrega elegible debe estar almacenada y tener fecha menor o igual a la fecha de retiro.

### Confirmación

Mostrar cantidad y peso seleccionado antes de crear el retiro.

Al confirmar:

1. Crear retiro.
2. Asociar las entregas seleccionadas.
3. Cambiar su estado a `retirado`.
4. Mostrar resumen final.

Si cualquier operación falla, no dejar retiros parciales ni entregas con estado inconsistente.

## Stock

### Vista pendiente

Tabla:

- Identificador.
- Fecha.
- Punto.
- Material.
- Peso.
- Días en acopio.

Orden por fecha ascendente para priorizar materiales antiguos.

### Vista agrupada

Tabla:

- Punto.
- Material.
- Kilogramos almacenados.

Filtrar por punto y material.

## Reportes

### Filtros comunes

- Fecha inicio.
- Fecha fin.
- Punto.
- Material.
- Estado.

### Reporte por periodo

Mostrar:

- Cantidad de entregas.
- Kilogramos totales.
- Desglose por material.
- Desglose por punto.
- Desglose por estado.

### Reporte por responsable

Mostrar:

- Responsable.
- Cantidad de entregas.
- Kilogramos totales.
- Promedio por entrega.

### Evolución mensual

Mostrar una tabla mensual:

- Mes.
- Cantidad de entregas.
- Kilogramos totales.

La visualización gráfica no es obligatoria en el MVP.

### Exportación

No incluir exportación PDF o Excel en el MVP.

## Administración

### Puntos de acopio

Formulario: nombre y dirección.

Acciones:

- Crear.
- Editar.
- Ver entregas relacionadas.

No mostrar eliminación si existen entregas. Informar por qué no puede eliminarse.

### Tipos de material

Formulario: nombre.

Acciones:

- Crear.
- Editar.

No permitir nombres duplicados.

### Usuarios

Formulario: nombre, email, contraseña inicial y rol.

Acciones:

- Crear.
- Editar nombre, email y rol.
- Desactivar no forma parte del MVP; no crear la acción.

## Estados globales

### Carga

- Reservar espacio en indicadores y tablas.
- Deshabilitar acciones que puedan duplicar una operación.

### Error

- Mostrar ubicación en el campo o contexto de la acción.
- No mostrar stack traces.
- Mantener los datos ingresados después de un error.

### Éxito

- Mensaje corto persistente hasta la siguiente navegación.
- Mantener el usuario en la vista creada o llevarlo al listado según el flujo.

### Sin autorización

- Mostrar error 403 con enlace al inicio.
- No mostrar opciones de administración a operadores.

### Sin datos

- Explicar el motivo.
- Mostrar acción principal cuando corresponda.

## Responsive

### Breakpoints

- `< 768 px`: navegación móvil y formularios a una columna.
- `768–1023 px`: navegación compacta y tablas con desplazamiento.
- `>= 1024 px`: navegación lateral y layout completo.

### Prioridad móvil

1. Resumen.
2. Nueva entrega.
3. Pendientes de retiro.
4. Consultas y filtros.
5. Administración avanzada.

## Criterios de aceptación UX

- Todas las pantallas indican carga, éxito, error y vacío.
- Los formularios conservan datos ante errores de servidor.
- Los filtros pueden combinarse y aplicarse explícitamente.
- Las acciones críticas requieren confirmación.
- No se puede crear una inconsistencia visible entre estado y retiro.
- Los datos sensibles no aparecen en listados.
- Los elementos interactivos funcionan con teclado y nombres accesibles.
