# Módulo 2: UI/UX

## Principio de integración

El Módulo 1 es propietario de `base.html`, la navegación global y los estilos compartidos. El Módulo 2 no introduce otra paleta, tipografía, framework, estructura HTML ni biblioteca de iconos. Todas sus páginas extienden `base.html`.

## Sistema visual heredado

- Barra superior verde bosque `#173F35`, altura 64 px.
- Menú lateral blanco, ancho 240 px; enlace activo con fondo `#E8F3EC` y texto `#27734B`.
- Fondo de contenido `#F5F7F5`; contenido centrado, padding 24 px.
- Tipografía Inter.
- Títulos con `page-header`, `eyebrow` y `page-title`.
- Tarjetas blancas, borde `#E1E7E2`, radio 10 px y sombra ligera.
- Botón principal `btn btn-primary-app`; acciones secundarias `btn-outline-success`, `btn-outline-secondary` y `btn-outline-danger`.
- Tablas Bootstrap con clase `table table-hover align-middle`; `app.css` aplica encabezado verde bosque, filas alternadas y bordes comunes.
- Formularios con `form-label`, `form-control`, etiquetas superiores y altura mínima 40 px.
- Iconos Lucide, sin emojis ni bibliotecas adicionales.

## Listado de puntos

Encabezado: eyebrow `Módulo 2 · Catálogos`, título `Puntos de acopio` y descripción breve. Admin ve el botón `Registrar punto`; operador solo consulta.

Tabla: Código, Nombre, Dirección y Acciones (solo admin). Las acciones Editar y Eliminar se ubican en la última columna. La eliminación solicita confirmación y envía POST con CSRF.

## Listado de materiales

Mismo patrón visual. Columnas: Código, Nombre del material y Acciones (solo admin). El botón de alta se muestra únicamente a admin.

## Formularios

Tarjeta de ancho máximo 720 px. Etiquetas encima de los campos, asterisco para campos obligatorios, límites de longitud visibles y textos de ayuda. Botones finales: Guardar/Registrar y Cancelar. Los valores enviados se conservan si la validación falla.

## Responsive y accesibilidad

- Las tablas se colocan dentro de `table-responsive`.
- Los encabezados usan `scope="col"`.
- Todos los campos tienen `label` asociado.
- Los botones incluyen texto además del icono.
- Las acciones de eliminación usan formularios POST, nunca enlaces GET.
- En pantallas pequeñas los encabezados y acciones pueden envolver sin provocar desbordamiento horizontal de toda la página.
