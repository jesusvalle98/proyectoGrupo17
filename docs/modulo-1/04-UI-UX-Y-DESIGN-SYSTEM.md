# Módulo 1: UI/UX y sistema visual

## Alcance

Este documento es la única fuente de verdad para el diseño del sistema. Define
la paleta, tipografía, componentes, `base.html`, login, navegación, dashboard y
página de usuarios. Todos los módulos extienden `base.html` y aplican estas
reglas; no mantienen guías visuales separadas.

La interfaz usa Jinja2, HTML, Bootstrap 5.3.3 y JavaScript. No usa framework
SPA.

Los recursos visuales se cargan desde estas versiones fijas:

- Bootstrap 5.3.3 CSS y JavaScript desde jsDelivr.
- Inter 400, 500, 600 y 700 desde Google Fonts.
- Lucide 0.468.0 desde unpkg; inicializar los iconos Lucide después de cargar
  cada vista.

## Identidad visual

- Nombre completo: **Sistema de Gestión de Residuos Reciclables**.
- Verde bosque `#173F35`: barra superior, encabezados de tablas y títulos
  principales.
- Verde natural `#27734B`: acciones principales, enlaces seleccionados e
  iconos.
- Verde suave `#E8F3EC`: selección y fondos secundarios.
- Fondo `#F5F7F5`; tarjetas y formularios `#FFFFFF`.
- Texto principal `#26332D`; texto secundario `#718078`; bordes `#E1E7E2`.
- Estados: éxito `#198754`, error `#DC3545`, advertencia `#FFC107`,
  información `#0D6EFD`.
- No se introducen otros colores principales.

## Tipografía

Usar Inter en toda la aplicación, cargada desde Google Fonts:

```html
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
```

| Uso | Tamaño | Peso |
|---|---:|---:|
| Título principal | 26 px | 700 |
| Subtítulo | 22 px | 600 |
| Título de sección | 18 px | 600 |
| Texto y botones | 14 px | 400 / 600 |
| Etiquetas y texto auxiliar | 12 px | 500 / 400 |

## Estructura común

- Barra superior verde bosque, altura `64px`, con nombre del sistema y
  usuario autenticado. Usar el icono Lucide `recycle` como símbolo visual.
- Menú lateral blanco, ancho `240px`, con iconos lineales y texto `#26332D`.
- Elemento seleccionado con fondo `#E8F3EC` y texto `#27734B`.
- Área de contenido con fondo `#F5F7F5` y padding `24px`.
- En móvil, el menú lateral se convierte en navegación contraíble de Bootstrap.
- Todos los módulos extienden `base.html`; ninguno crea una estructura HTML
  independiente.

El menú contiene Inicio (`main.dashboard`), Puntos de acopio (`puntos.listar`),
Materiales (`materiales.listar`), Entregas (`entregas.listar`), Retiros
(`retiros.listar`), Reportes (`reportes.index`) y Usuarios (`admin.usuarios`).
Usuarios solo aparece para `admin`. Los enlaces de módulos todavía no
registrados aparecen deshabilitados, nunca apuntan a rutas inexistentes.

## Login

- `GET /login` muestra el formulario; `POST /login` lo procesa.
- Tarjeta blanca centrada, ancho máximo `28rem`.
- Campos `Correo electrónico` y `Contraseña`, con etiquetas encima.
- Inputs de `40px` de alto, borde `#E1E7E2`, radio `6px`; separación vertical
  `16px`.
- Botón `Iniciar sesión` verde natural, altura `38px`, radio `6px`.
- Error de credenciales: «Correo o contraseña incorrectos».
- Conservar el correo tras un error; nunca repoblar la contraseña.
- Validar CSRF y mostrar errores debajo del campo correspondiente.

## Dashboard

- `GET /` requiere sesión.
- Mostrar título, saludo, nombre y rol.
- Mostrar accesos en tarjetas blancas con radio `10px`, borde discreto y sombra
  ligera.
- No mostrar métricas ni datos de negocio en el Módulo 1.
- Los accesos a módulos no registrados permanecen deshabilitados.

## Usuarios

- La opción Usuarios y su página solo son visibles para `admin`.
- La ruta de la página es `GET /usuarios`.
- Mostrar tabla con nombre, correo y rol.
- Permitir cambiar el rol entre `admin` y `operador`.
- Encabezado de tabla verde bosque con texto blanco; filas alternadas blanco y
  gris claro; altura aproximada `45px`; acciones en la última columna.

## Componentes

### Botones

| Acción | Clase |
|---|---|
| Registrar / agregar | `btn btn-primary-app` |
| Guardar | `btn btn-success` |
| Cancelar | `btn btn-secondary` |
| Eliminar | `btn btn-danger` |
| Editar | `btn btn-warning` |
| Consultar | `btn btn-outline-success` |

Todos miden aproximadamente `38px` de alto, usan texto de `14px` y radio de
borde de `6px`. `btn-primary-app` usa fondo `#27734B` y texto blanco.

### Tablas, formularios y tarjetas

- Todas las tablas usan Bootstrap. Encabezado `#173F35` con texto blanco,
  filas alternadas blanco / `#F5F7F5`, texto de `13–14px` y bordes `#E1E7E2`.
- Formularios usan etiquetas superiores, inputs de `40px`, radio `6px`,
  separación de `16px`, fondo blanco y mensajes debajo de los campos. Guardar y
  Cancelar van al final del formulario.
- Tarjetas usan fondo blanco, radio `10px`, borde `#E1E7E2` y sombra ligera.
  Las tarjetas de métricas usan número destacado, descripción secundaria e
  icono verde.
- Las tablas colocan las acciones en la última columna e incluyen búsqueda y
  paginación cuando el conjunto de datos lo requiera.
- Espaciado: `4px`, `8px`, `16px`, `24px` y `32px`.

### Iconos y gráficos

- Lucide Icons es la única biblioteca de iconos. Usar trazo lineal, tamaño de
  `18–22px` y preferentemente color `#27734B`.
- Iconos: Inicio `layout-dashboard`; Puntos `map-pin`; Materiales `recycle`;
  Entregas `clipboard-list`; Retiros `truck`; Reportes `chart-column`;
  Usuarios `users`.
- No usar emojis como iconos ni mezclar bibliotecas.
- Chart.js se reserva para los gráficos del módulo de reportes; el Módulo 1 no
  incluye gráficos.

## Accesibilidad y responsive

- Asociar etiquetas a campos; permitir navegación por teclado y mantener foco
  visible.
- Acompañar cada estado con texto; el color nunca es la única señal.
- Mantener contraste legible y mensajes de error asociados al formulario.
- Login, menú y dashboard no presentan desplazamiento horizontal en móvil.

## Criterios de aceptación

- Login, dashboard y usuarios usan la paleta, tipografía y componentes de este
  documento.
- Barra superior, menú y contenido respetan las dimensiones establecidas.
- Solo `admin` ve y puede abrir Usuarios; el servidor también comprueba el rol.
- Las vistas de todos los módulos heredan `base.html`.
- El logout se ejecuta por `POST` con CSRF y redirige al login.
