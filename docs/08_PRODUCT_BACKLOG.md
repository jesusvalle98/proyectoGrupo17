# 08 — Product Backlog

## Convención

- `EP`: épica.
- `US`: historia de usuario.
- `T`: tarea técnica.
- Prioridad: `P0` crítica, `P1` alta, `P2` media.
- Tamaño: `XS`, `S`, `M`, `L`.

## EP-01 — Fundación técnica

### US-01 — Preparar aplicación Flask

Como equipo de desarrollo quiero una aplicación Flask inicial para comenzar módulos independientes sin conflictos.

- P0, M
- Application factory.
- Configuración por entorno.
- Manejo centralizado de errores.
- Health check.
- **Hecho cuando:** la aplicación inicia y responde correctamente.

### US-02 — Conectar MySQL

Como equipo de desarrollo quiero una conexión configurable a MySQL para persistir datos.

- P0, M
- Variables de entorno.
- Inicialización de esquema.
- Carga opcional de seed.
- **Hecho cuando:** una instancia limpia crea y poblala base.

### US-03 — Configurar autenticación

Como usuario quiero iniciar sesión para acceder según mi rol.

- P0, M
- Login seguro.
- Logout.
- Sesión actual.
- Mensaje genérico ante credenciales inválidas.
- **Hecho cuando:** usuarios seed pueden iniciar sesión y cerrar sesión.

## EP-02 — Usuarios y autorización

### US-04 — Gestionar usuarios

Como administrador quiero crear y listar usuarios para asignar responsables y roles.

- P1, M
- Campos definidos por la API.
- Contraseña hasheada.
- Email único.
- Rol válido.
- **Hecho cuando:** se crea un operador y un administrador sin exponer el hash.

### US-05 — Restringir administración

Como administrador quiero que solo mi rol acceda a administración para proteger datos maestros.

- P0, S
- Validación servidor.
- Interfaz oculta para operador.
- `403` correcto.
- **Hecho cuando:** un operador recibe acceso denegado.

## EP-03 — Maestros

### US-06 — Gestionar puntos de acopio

Como administrador quiero registrar puntos para asociar entregas a ubicaciones reales.

- P0, M
- Crear, listar, editar y consultar.
- Nombre único.
- Dirección obligatoria.
- Bloquear eliminación referenciada.
- **Hecho cuando:** el seed y nuevas altas pasan las reglas.

### US-07 — Gestionar tipos de material

Como administrador quiero registrar tipos de material para clasificar entregas.

- P0, S
- Crear, listar, editar y consultar.
- Nombre único.
- Bloquear eliminación referenciada.
- **Hecho cuando:** Papel, Plástico, Vidrio y Cartón siguen disponibles.

## EP-04 — Entregas

### US-08 — Registrar entrega

Como operador quiero registrar una entrega para conocer peso, fecha y origen.

- P0, L
- Fecha, responsable, peso, punto, material y usuario.
- Estado almacenado por defecto.
- Peso positivo.
- Creación transaccional.
- **Hecho cuando:** una entrega válida aparece en listados y reportes.

### US-09 — Consultar entregas

Como operador quiero consultar entregas con filtros para resolver búsquedas operativas.

- P0, M
- Filtros por responsable, punto, material, estado y fecha.
- Paginación.
- Detalle completo.
- **Hecho cuando:** todos los filtros respetan datos reales.

### US-10 — Consultar entregas pesadas

Como operador quiero detectar entregas con peso mínimo para priorizar almacenamiento.

- P1, S
- Filtro `peso_minimo`.
- Orden por peso.
- **Hecho cuando:** una entrega de 100 kg aparece y una menor no aparece.

### US-11 — Asociar entrega a retiro

Como operador quiero retirar una entrega almacenada para actualizar el inventario.

- P0, L
- Selección de retiro elegible.
- Estado y retiro coherentes.
- Fecha compatible.
- Concurrencia controlada.
- **Hecho cuando:** la entrega cambia a retirada sin inconsistencias.

## EP-05 — Retiros

### US-12 — Registrar retiro

Como operador quiero crear un retiro para registrar destino y fecha de salida.

- P0, L
- Usuario responsable.
- Fecha y destino.
- Entregas seleccionadas.
- Operación transaccional.
- **Hecho cuando:** retiro e entregas quedan asociados o se revierte todo.

### US-13 — Consultar retiro

Como operador quiero ver las entregas de un retiro para comprobar una salida.

- P1, M
- Datos del retiro.
- Lista de entregas.
- Peso total.
- Usuario responsable.
- **Hecho cuando:** el detalle coincide con los agregados.

### US-14 — Validar coherencia de fechas

Como operador quiero impedir retiros anteriores a entregas para preservar integridad.

- P0, S
- Validar todas las entregas seleccionadas.
- Mostrar conflicto claro.
- **Hecho cuando:** una entrega posterior al retiro devuelve `409`.

## EP-06 — Stock e inventario

### US-15 — Mostrar entregas pendientes

Como operador quiero ver entregas almacenadas para decidir qué retirar.

- P0, M
- Solo estado almacenado.
- Días en acopio.
- Orden por antigüedad.
- **Hecho cuando:** el stock pendiente coincide con la base.

### US-16 — Mostrar stock agregado

Como operador quiero ver kilogramos almacenados por punto y material.

- P0, M
- Agrupación punto/material.
- Filtros opcionales.
- Pesos con dos decimales.
- **Hecho cuando:** suma coincide con entregas almacenadas.

## EP-07 — Reportes

### US-17 — Reporte por periodo

Como responsable quiero conocer el total recolectado en un periodo.

- P0, M
- Fechas inclusivas.
- Conteo y suma.
- Respuesta sin datos como cero.
- **Hecho cuando:** octubre 2026 coincide con `03_consultas.sql`.

### US-18 — Reporte por material

Como responsable quiero comparar materiales recolectados.

- P0, M
- Conteo y kilogramos.
- Orden por total.
- **Hecho cuando:** los totales coinciden con seed.

### US-19 — Reporte por punto

Como responsable quiero comparar puntos de acopio.

- P0, M
- Conteo y kilogramos.
- Cruce punto/material opcional.
- **Hecho cuando:** el cruce coincide con el seed.

### US-20 — Reporte por responsable

Como responsable quiero conocer aportes por persona.

- P1, S
- Cantidad, suma y promedio.
- **Hecho cuando:** coinciden los resultados semilla.

### US-21 — Reporte por estado y mes

Como responsable quiero observar salidas, stock y evolución mensual.

- P1, M
- Totales por estado.
- Evolución septiembre-noviembre.
- **Hecho cuando:** ambos reportes coinciden con consultas.

## EP-08 — Experiencia web

### US-22 — Crear navegación responsiva

Como usuario quiero navegar desde escritorio y móvil para operar desde cualquier dispositivo.

- P0, M
- Barra lateral o menú móvil.
- Estados activos.
- Acciones según rol.
- **Hecho cuando:** navegación pasa breakpoints.

### US-23 — Implementar formularios consistentes

Como usuario quiero formularios claros para reducir errores.

- P0, M
- Etiquetas, ayuda y errores.
- Confirmación de acciones críticas.
- Conservación ante errores.
- **Hecho cuando:** todas las pantallas siguen el design system.

### US-24 — Implementar tablas y estados vacíos

Como usuario quiero identificar datos y estados sin ambigüedad.

- P1, M
- Estados almacenado y retirado.
- Estado vacío.
- Carga y error.
- Responsive.
- **Hecho cuando:** listados siguen patrón común.

## EP-09 — Calidad y seguridad

### US-25 — Probar reglas críticas

Como equipo quiero pruebas para garantizar integridad.

- P0, L
- Entrega y retiro.
- Fechas.
- Roles.
- Eliminaciones.
- Reportes.
- **Hecho cuando:** la suite crítica pasa en MySQL limpio.

### US-26 — Probar API

Como equipo quiero pruebas HTTP para asegurar el contrato.

- P0, L
- Login.
- Códigos de respuesta.
- Validación.
- Permisos.
- **Hecho cuando:** casos de éxito y error pasan.

### US-27 — Preparar despliegue

Como equipo quiero desplegar reproduciblemente para entregar el sistema.

- P1, M
- Variables de entorno.
- Servidor WSGI.
- Backup.
- Health check.
- **Hecho cuando:** una instancia limpia queda disponible.

## Dependencias

1. US-01 y US-02 bloquean todas las funciones persistentes.
2. US-03 bloquea rutas protegidas.
3. US-06 y US-07 deben existir antes de US-08.
4. US-08 precede US-09, US-11 y US-15.
5. US-12 precede US-13.
6. US-14 debe implementarse antes de cerrar US-12.
7. US-15 y US-16 dependen de US-08.
8. US-17 a US-21 dependen de datos semilla y US-08.
9. US-22 a US-24 dependen de endpoints correspondientes.
10. US-25 y US-26 cierran el backlog funcional.
