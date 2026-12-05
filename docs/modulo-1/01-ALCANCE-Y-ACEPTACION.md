# Modulo 1: alcance y aceptacion

## Objetivo

Crear la base Flask, el acceso de usuarios, los roles, el dashboard y la
plantilla Jinja2 que compartirán los demás módulos.

Este contrato concreta el Módulo 1 de [`../../plan.md`](../../plan.md) y cumple
los requisitos de [`../../proyecto_web_3.md`](../../proyecto_web_3.md).

## Incluido

- Factory Flask, configuración y conexión a MySQL/MariaDB.
- Inicio y cierre de sesión web.
- Inicio de sesión JWT para la API y autorización por rol.
- Vista de usuarios para que un administrador consulte cuentas y asigne los
  roles `admin` y `operador`.
- Formularios web protegidos contra CSRF.
- `base.html`, página de login y dashboard.
- Registro de blueprints y navegación común para integrar los demás módulos.
- Pruebas automáticas de configuración, login, logout, JWT y permisos.
- Actualización del [`../../README.md`](../../README.md) con instrucciones
  reproducibles para que los integrantes preparen el entorno después de clonar
  el repositorio.

## Fuera de alcance

- CRUD de puntos, materiales, entregas, retiros, stock y reportes. Los
  implementan sus módulos respectivos.
- Alta, edición de datos personales, cambio de contraseña y eliminación de
  cuentas. Las cuentas iniciales se cargan mediante el seed existente; este
  módulo solo permite consultar usuarios y cambiar su rol.
- Consultas o métricas de negocio en el dashboard. El dashboard muestra la
  identidad del usuario y accesos a módulos.
- Cambios a las tablas existentes.

## Contrato de roles

| Funcionalidad | `admin` | `operador` |
|---|---:|---:|
| Acceder al dashboard | Sí | Sí |
| Consultar puntos y materiales | Sí | Sí |
| Crear, editar o eliminar puntos y materiales | Sí | No |
| Crear y consultar entregas | Sí | Sí |
| Crear y consultar retiros | Sí | Sí |
| Consultar stock e informes | Sí | Sí |
| Consultar usuarios y cambiar su rol | Sí | No |

Cada módulo aplica estos permisos en el servidor. Ocultar un enlace no sustituye
la autorización de la ruta o endpoint.

## Rutas del módulo

- `GET /login`: formulario de acceso; redirige al dashboard si ya hay sesión.
- `POST /login`: valida credenciales y crea sesión web.
- `POST /logout`: requiere sesión y CSRF; cierra la sesión.
- `GET /`: dashboard; requiere sesión.
- `GET /usuarios`: gestión de roles; requiere sesión y rol admin.
- `POST /api/v1/auth/login`: autenticación JSON y emisión de JWT.
- `GET /api/v1/auth/me`: devuelve el usuario autenticado por JWT.
- `GET /api/v1/usuarios`: lista usuarios; solo admin.
- `PUT /api/v1/usuarios/{id}`: actualiza el rol; solo admin.

Los detalles de solicitudes y respuestas están en
[`03-CONTRATO-AUTH-API.md`](03-CONTRATO-AUTH-API.md).

## Criterios de aceptación

1. `create_app(config=None)` crea la aplicación y permite inyectar configuración
   de pruebas.
2. La aplicación conecta con las tablas existentes y no crea ni modifica el
   esquema al iniciar.
3. Un usuario con credenciales válidas inicia sesión; usuario inexistente y
   contraseña incorrecta muestran el mismo error público.
4. `POST /logout` elimina la sesión. Solicitudes posteriores a rutas protegidas
   redirigen al login.
5. Solicitudes sin autenticación reciben redirección al login en HTML y `401`
   en JSON.
6. Un operador recibe `403` al invocar una operación exclusiva de admin.
7. Admin puede listar usuarios y actualizar su rol; operador recibe `403`.
8. La aplicación rechaza el cambio que dejaría el sistema sin ningún
   administrador.
9. Todos los endpoints de API requieren JWT, excepto
   `POST /api/v1/auth/login`. Los recursos implementan `GET`, `POST`, `PUT` y
   `DELETE`.
10. Ninguna respuesta ni log contiene contraseñas, hashes, tokens o secretos.
11. Los formularios HTML que cambian estado validan CSRF.
12. `base.html` muestra navegación, usuario y rol, y permite que otros
    blueprints inserten sus páginas sin duplicar la estructura.
13. El dashboard muestra los módulos registrados y permitidos para el usuario,
    sin fallar cuando un blueprint todavía no está instalado.
14. Las pruebas se ejecutan sin acceder a una base de datos productiva.
15. El README permite preparar el entorno desde un clon limpio: crear el
    entorno virtual, instalar dependencias, configurar variables, inicializar
    MySQL, ejecutar la aplicación y correr las pruebas.
16. El README documenta la estructura de la aplicación y cómo registrar los
    blueprints de otros módulos.
17. El README no contiene secretos y advierte que el esquema inicial elimina
    y recrea la base de datos.
