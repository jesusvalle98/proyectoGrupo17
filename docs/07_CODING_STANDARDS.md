# 07 — Coding Standards

## Objetivo

Establecer reglas pequeñas y verificables para que cinco agentes implementen módulos independientes sin romper interfaces comunes.

## Organización

Separar:

- rutas;
- servicios;
- repositorios;
- validación;
- modelos;
- plantillas;
- JavaScript;
- pruebas.

No mezclar SQL, autorización y renderizado en una ruta.

## Python

- Usar Python 3.12+.
- Seguir PEP 8.
- Preferir nombres descriptivos en inglés y snake_case.
- Mantener funciones pequeñas y con una responsabilidad.
- Usar type hints en funciones públicas y modelos.
- Evitar clases grandes y globals mutables.
- Usar excepciones de dominio en lugar de valores falsos.

Ejemplo:

```python
def create_entrega(data: dict, user_id: int) -> Entrega:
    validate_entrega(data)
    return entrega_repository.create(data, user_id)
```

## Flask

- Usar application factory.
- Usar blueprints por dominio.
- Configurar desde variables de entorno.
- Separar configuración de desarrollo y producción.
- Usar errores de Flask centralizados.
- No leer `request.json` sin validar.
- No acceder a base de datos fuera de servicios o repositorios.

## SQL

- Usar parámetros preparados.
- Nunca concatenar valores del usuario.
- Mantener nombres consistentes con `01_schema.sql`.
- Respetar columnas existentes.
- Usar alias cortos y legibles en joins.
- Agrupar siempre por columnas seleccionadas.
- Usar transacciones para operaciones relacionadas.
- No crear índices sin justificar consultas reales.

Ejemplo permitido:

```sql
SELECT *
FROM entrega
WHERE id_punto = %s
  AND fecha BETWEEN %s AND %s;
```

## Archivos y nombres

- Módulos Python: `snake_case`.
- Rutas: `kebab-case` en URL.
- JSON: `snake_case` para mantener relación con SQL.
- Plantillas Jinja: `snake_case.html`.
- Archivos estáticos: `snake_case.css/js`.
- Constantes: `UPPER_SNAKE_CASE`.

## HTML

- Usar HTML semántico.
- Asociar etiquetas y campos.
- Evitar inline JavaScript.
- Evitar estilos inline.
- Usar plantillas base y parciales.
- Mantener tablas con encabezados accesibles.
- Los textos visibles deben estar en español.

## CSS

- Usar variables del design system.
- Prefijar componentes si aumenta claridad.
- Evitar valores mágicos; reutilizar la escala de espaciado.
- Preferir layout responsive con CSS grid o flex.
- No usar librerías visuales sin aprobación.
- Mantener estilos específicos junto a componentes o en módulos CSS definidos.

## JavaScript

- Vanilla JavaScript como base.
- No mutar datos antes de validación servidor.
- Cargar funciones solo en las páginas necesarias.
- Usar `fetch` para mejorar UX sin duplicar reglas.
- Mostrar estados de carga y error.
- Deshabilitar acciones que puedan duplicar envíos.
- No almacenar tokens o datos sensibles en localStorage.

## Validación

Validar en:

- formulario o DTO;
- servicio;
- base de datos.

Validaciones mínimas:

- peso mayor que cero;
- estado permitido;
- retiro compatible;
- fecha retiro no anterior;
- email válido y único;
- rol permitido;
- strings dentro de longitud definida.

No confiar en validación del navegador.

## Errores

Usar códigos centralizados definidos en `06_API_SPEC.md`.

Para HTML:

- mostrar mensajes accionables;
- conservar datos válidos;
- asociar error al campo;
- no revelar detalles internos.

Para API:

- usar el objeto `error`;
- no mostrar SQL;
- no mostrar stack traces;
- incluir `fields` solo cuando existan errores de campo.

## Seguridad

- Hash de contraseña con Werkzeug.
- Cookie segura en producción.
- Autorización por rol en cada ruta sensible.
- Parametrización obligatoria.
- Protección CSRF en formularios.
- Rotación de sesión tras login.
- No registrar secretos, contraseñas ni hashes.
- Revisar uploads si se agregan; no formar parte del MVP.
- Validar cabeceras y tamaño de solicitudes.

## Configuración

Usar variables de entorno para:

- entorno;
- secreto;
- base de datos;
- seguridad de cookies.

No incorporar `.env` con secretos al repositorio.

## Pruebas

Cada cambio debe incluir pruebas.

Herramientas:

- pytest;
- pytest-flask;
- sqlite solo si no altera semántica MySQL crítica.

Para pruebas de integridad física usar MySQL o MariaDB.

### Casos mínimos

- Peso cero y negativo rechazados.
- Estados inválidos rechazados.
- Retiro nulo con estado retirado rechazado.
- Retiro existente con estado almacenado rechazado.
- Entrega posterior al retiro rechazada.
- Operador no accede a rutas admin.
- Reportes coinciden con seed.
- Eliminación referenciada rechazada.
- Transacciones de retiro completas o reversadas.

### Convenciones

- Archivos `test_<dominio>.py`.
- Arrange–act–assert.
- Fixtures reutilizadas.
- No usar datos compartidos entre pruebas.
- Limpiar o recrear base por sesión o clase.
- Los tests de reportes usan rangos explícitos.

## Cobertura

Cobertura mínima recomendada:

- servicios críticos: 90%.
- rutas autenticadas: casos éxito y autorización.
- repositorios: filtros y errores.
- total: al menos 80%.

La cobertura no sustituye pruebas de negocio.

## Git

- Rama por tarea corta.
- Commits pequeños y coherentes.
- No mezclar refactor con cambio funcional no relacionado.
- No incluir archivos generados ni secretos.
- No subir base local ni configuraciones privadas.

### Mensaje de commit

Formato:

```text
tipo: descripción breve
```

Tipos:

- `feat`
- `fix`
- `docs`
- `test`
- `refactor`
- `chore`

Ejemplo:

```text
feat: registrar entrega almacenada
```

Cuando se cree un commit en esta sesión, incluir el trailer configurado por el entorno.

## Pull requests

Una PR debe incluir:

- objetivo;
- archivos principales;
- pruebas ejecutadas;
- migraciones o cambios SQL;
- riesgos;
- capturas solo si cambia UI.

No mezclar cambios de múltiples tareas independientes.

## Revisión

Antes de aprobar:

- ejecutar pruebas dirigidas;
- revisar autorización;
- revisar transacciones;
- revisar SQL preparado;
- confirmar comportamiento sin datos;
- confirmar mensajes de error;
- verificar responsive si cambia UI.

## Dependencias

- Instalar solo lo necesario.
- Fijar versiones principales o rango compatible.
- Registrar dependencias en `requirements.txt` o `pyproject.toml`.
- Separar dependencias de desarrollo si el proyecto lo soporta.
- No actualizar dependencias sin tarea relacionada.

## Estructura de un módulo

Cada módulo debe tener límites claros:

```text
module/
├── routes.py
├── schemas.py
├── service.py
├── repository.py
├── templates/
└── tests/
```

No todos los módulos requieren cinco archivos si el código permanece simple, pero sí deben respetar responsabilidades.

## Logs

- Nivel INFO para acciones exitosas.
- Nivel WARNING para permisos, conflictos y datos incompletos.
- Nivel ERROR para fallos inesperados.
- No incluir información sensible.
- Identificar operación y recurso, no payload completo.

## Commits y datos

- No modificar seed para ocultar fallos.
- No alterar consultas semilla sin actualizar documentación.
- No cambiar IDs seed sin justificar pruebas existentes.
- Mantener compatibilidad con datos incluidos en `02_seed.sql`.

## Criterios de calidad

Una implementación está lista cuando:

- pasa pruebas relevantes;
- no mezcla responsabilidades;
- valida y autoriza;
- usa transacciones en operaciones críticas;
- documenta cambios públicos;
- no expone secretos;
- mantiene interfaz estable;
- funciona con datos semilla.
