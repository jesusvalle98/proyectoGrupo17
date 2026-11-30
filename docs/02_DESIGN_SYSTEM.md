# 02 — Design System

## Dirección visual

El producto combina confianza administrativa con lenguaje ambiental sobrio. Usar superficies claras, bordes discretos, estados semánticos y densidad compacta para formularios y tablas operativas.

## Principios

- Legibilidad sobre decoración.
- Acciones críticas siempre identificables.
- Estados visibles con texto y color.
- Diseño consistente entre tablas, formularios y reportes.
- Accesible desde escritorio y móvil.

## Fundaciones

### Paleta

| Token | Hex | Uso |
|---|---|---|
| `--color-primary` | `#176B45` | Navegación, acciones principales, enlaces |
| `--color-primary-hover` | `#105736` | Hover de acciones principales |
| `--color-primary-soft` | `#E9F4EE` | Fondos seleccionados y resaltados |
| `--color-success` | `#247A4B` | Éxito y estado retirado |
| `--color-warning` | `#A86613` | Pendiente o atención |
| `--color-danger` | `#B42318` | Errores y acciones destructivas |
| `--color-info` | `#2563A7` | Información secundaria |
| `--color-text` | `#1F2933` | Texto principal |
| `--color-text-muted` | `#667085` | Texto secundario |
| `--color-border` | `#D0D5DD` | Bordes y divisores |
| `--color-background` | `#F5F7F6` | Fondo general |
| `--color-surface` | `#FFFFFF` | Tarjetas, paneles y formularios |

No usar color como única señal de estado.

### Tipografía

- Familia principal: stack local sin dependencia externa, por ejemplo `Inter, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif`.
- Título de página: 28 px / 1.2 / 700.
- Título de sección: 20 px / 1.3 / 700.
- Texto base: 16 px / 1.5 / 400.
- Texto secundario: 14 px / 1.4 / 400.
- Etiqueta: 14 px / 1.4 / 600.
- Datos numéricos: usar la misma fuente con `tabular-nums`.

### Espaciado

Escala: `4, 8, 12, 16, 24, 32, 48`.

- Padding compacto: 12 px.
- Padding de tarjeta: 16 o 24 px.
- Separación estándar entre campos: 16 px.
- Máximo recomendado de ancho de formulario: 720 px.
- Contenido administrativo: máximo 1280 px, centrado.

### Bordes y elevación

- Radio pequeño: 6 px.
- Radio de tarjeta: 8 px.
- Borde estándar: 1 px solid `--color-border`.
- Sombra ligera: `0 2px 8px rgba(31, 41, 51, 0.08)`.
- Usar elevación solo en tarjetas y menú activo.

## Layout

### Navegación

- Barra lateral de escritorio con `min-width: 240px`.
- En móvil, barra superior compacta y menú desplegable.
- Navegación de MVP:
  - Inicio
  - Entregas
  - Retiros
  - Stock
  - Reportes
  - Administración, solo `admin`

### Página

Estructura vertical:

1. Encabezado con título y acción principal.
2. Filtros o resumen, cuando corresponda.
3. Contenido principal.
4. Paginación o estado vacío.

Las acciones de escritura deben estar arriba a la derecha en escritorio y ocupar ancho completo en móvil.

## Componentes

### Botones

- Primario: acción principal de la página.
- Secundario: alternativa reversible.
- Peligro: eliminación o rechazo confirmado.
- Texto: navegación o acción secundaria.
- Altura estándar: 40 px.
- Estado deshabilitado: 50 % de opacidad y cursor `not-allowed`.

### Campos

- Etiqueta visible arriba del campo.
- Texto de ayuda debajo solo cuando sea necesario.
- Error debajo del campo, con icono o prefijo textual.
- Foco con borde primario y anillo visible.
- Campos obligatorios marcados con `*` y texto de leyenda.
- Validar al enviar; revalidar al corregir el campo.

### Tabla

- Encabezado con fondo `#F8FAF9`.
- Filas con separador horizontal.
- Hover suave opcional.
- Valores numéricos alineados a la derecha.
- Fechas en formato `DD/MM/YYYY`.
- Pesos con dos decimales y sufijo `kg`.
- Acciones compactas y texto descriptivo.
- En móvil, convertir columnas secundarias en tarjetas o permitir desplazamiento controlado.

### Tarjeta de resumen

- Contenido máximo: título, valor principal y contexto.
- Valor principal sin abreviaturas ambiguas.
- Ejemplo: `1.749,00 kg recolectados`.

### Estado

| Estado | Presentación |
|---|---|
| `almacenado` | Amarillo suave, texto “Almacenado” |
| `retirado` | Verde suave, texto “Retirado” |
| Éxito | Verde con mensaje persistente breve |
| Error | Rojo con texto descriptivo |
| Información | Azul con texto operativo |

No mostrar un estado solo mediante color.

### Alertas

- Éxito: operación realizada.
- Error: indicar qué corregir.
- Confirmación: mostrar la consecuencia de la acción.
- Descartar con una acción clara o temporalidad definida.

### Modal

Usar solo para confirmaciones críticas o acciones breves.

- Título y descripción.
- Confirmación principal a la derecha.
- Cancelar siempre disponible.
- Cerrar con Escape y clic fuera solo si no rompe una operación.
- Foco inicial en el elemento seguro o en el título.

### Estado vacío

Debe contener:

- Explicación breve.
- Acción pertinente cuando exista.
- Nunca mostrar una tabla vacía sin contexto.

## Formularios MVP

### Entrega

Campos: fecha, responsable, peso, punto, material y estado.

- Preseleccionar estado `almacenado`.
- Ocultar o deshabilitar retiro hasta seleccionar `retirado`.
- Mostrar confirmación si el peso excede un umbral configurado; no reemplazar la validación.

### Retiro

Campos: fecha, destino y usuario responsable.

- Mostrar entregas elegibles únicamente si:
  - estado `almacenado`;
  - fecha de entrega menor o igual a la fecha de retiro.

### Usuario

Campos: nombre, email, contraseña y rol.

- Ocultar hashes y contraseñas en listados.
- No permitir cambiar a una contraseña visible después de creada.

## Reportes

- Filtros visibles arriba.
- Rango de fechas con fecha inicio y fecha fin.
- Resumen agregado arriba del detalle.
- Tabla y contador de registros.
- Agrupaciones consistentes con nombres completos de material y punto.
- Fechas y pesos con formato localizado.
- Sin resultados: estado vacío específico.

## Accesibilidad

- Contraste mínimo WCAG AA para texto.
- Foco visible en controles interactivos.
- Formularios asociados mediante `<label for="">`.
- Mensajes de error asociados al campo con `aria-describedby`.
- Navegación y acciones accesibles con teclado.
- Iconos informativos acompañados de texto o `aria-label`.
- Las tablas deben tener encabezados `<th>`, alcance y relaciones semánticas.
- Los mensajes dinámicos deben anunciarse con `role="alert"` o `aria-live`.

## Iconografía

Usar una única librería de iconos, preferiblemente SVG embebido o sprite local. No incorporar iconos de colores inconsistentes.

Iconos funcionales mínimos:

- Agregar
- Editar
- Consultar
- Eliminar
- Filtrar
- Descargar, solo si se implementa
- Salir

## Convenciones

- Escribir etiquetas y estados en español neutro.
- No usar jerga técnica en pantallas orientadas al usuario.
- Títulos en formato oración.
- Confirmaciones positivas: “Entrega registrada”.
- Confirmaciones destructivas: incluir nombre o identificador del recurso.
