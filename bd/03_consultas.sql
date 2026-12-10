
-- =====================================================================
-- Sistema de Gestión de Residuos Reciclables
-- 03_consultas.sql
-- Consultas SQL utilizadas en el sistema Flask
-- Motor: MySQL
-- =====================================================================

USE reciclaje;


-- =====================================================================
-- PROBLEMA 1: Administración de puntos, materiales y usuarios
-- =====================================================================

-- 1.1 Listar los puntos de acopio
SELECT id_punto, nombre, direccion
FROM punto_acopio
ORDER BY id_punto DESC;


-- 1.2 Registrar un punto de acopio
INSERT INTO punto_acopio (nombre, direccion)
VALUES ('Nuevo punto', 'Nueva direccion');


-- 1.3 Consultar un punto específico para modificarlo
SELECT *
FROM punto_acopio
WHERE id_punto = 1;


-- 1.4 Modificar un punto de acopio
UPDATE punto_acopio
SET nombre = 'Punto actualizado',
    direccion = 'Direccion actualizada'
WHERE id_punto = 1;


-- 1.5 Comprobar si un punto tiene entregas antes de eliminarlo
SELECT id_entrega
FROM entrega
WHERE id_punto = 1;


-- 1.6 Listar los tipos de materiales
SELECT id_tipo, nombre
FROM tipo_material
ORDER BY id_tipo DESC;


-- 1.7 Registrar un tipo de material
INSERT INTO tipo_material (nombre)
VALUES ('Nuevo material');


-- 1.8 Consultar un material específico
SELECT *
FROM tipo_material
WHERE id_tipo = 1;


-- 1.9 Modificar un tipo de material
UPDATE tipo_material
SET nombre = 'Material actualizado'
WHERE id_tipo = 1;


-- 1.10 Comprobar si un material tiene entregas antes de eliminarlo
SELECT id_entrega
FROM entrega
WHERE id_tipo = 1;


-- 1.11 Listar los usuarios registrados
SELECT
    id_usuario AS id,
    nombre,
    email,
    rol
FROM usuario
ORDER BY id_usuario DESC;


-- 1.12 Buscar un usuario por su correo durante el inicio de sesión
SELECT *
FROM usuario
WHERE email = 'usuario@correo.com';


-- 1.13 Comprobar si un correo ya está registrado
SELECT id_usuario
FROM usuario
WHERE email = 'usuario@correo.com';


-- 1.14 Registrar un usuario
-- La contraseña se guarda como hash generado desde Flask.
INSERT INTO usuario (nombre, email, password_hash, rol)
VALUES ('Nombre del usuario', 'nuevo@correo.com', 'hash_generado', 'operador');


-- 1.15 Modificar los datos de un usuario
UPDATE usuario
SET nombre = 'Nombre actualizado',
    email = 'actualizado@correo.com',
    rol = 'operador'
WHERE id_usuario = 1;


-- 1.16 Comprobar si un usuario tiene entregas antes de eliminarlo
SELECT id_entrega
FROM entrega
WHERE id_usuario = 1;


-- 1.17 Comprobar si un usuario tiene retiros antes de eliminarlo
SELECT id_retiro
FROM retiro
WHERE id_usuario = 1;


-- =====================================================================
-- PROBLEMA 2: Registrar y consultar las entregas de materiales
-- =====================================================================

-- 2.1 Consultar las entregas con su punto de acopio y material
SELECT
    e.id_entrega,
    e.fecha,
    e.responsable,
    e.peso_kg,
    e.estado,
    p.nombre AS punto,
    m.nombre AS material
FROM entrega e
INNER JOIN punto_acopio p
    ON e.id_punto = p.id_punto
INNER JOIN tipo_material m
    ON e.id_tipo = m.id_tipo
ORDER BY e.fecha DESC, e.id_entrega DESC;


-- 2.2 Registrar una nueva entrega
-- El estado inicial de toda entrega es almacenado.
INSERT INTO entrega (
    fecha,
    responsable,
    peso_kg,
    estado,
    id_punto,
    id_tipo,
    id_usuario
)
VALUES (
    '2026-12-09',
    'Responsable de ejemplo',
    50,
    'almacenado',
    1,
    1,
    1
);


-- =====================================================================
-- PROBLEMA 3: Consultar las cantidades recolectadas por material y punto
-- =====================================================================

-- 3.1 Cantidad total recolectada por cada material en un periodo
SELECT
    m.nombre AS material,
    SUM(e.peso_kg) AS total_kg
FROM entrega e
INNER JOIN tipo_material m
    ON e.id_tipo = m.id_tipo
WHERE e.fecha BETWEEN '2026-12-01' AND '2026-12-31'
GROUP BY m.nombre
ORDER BY m.nombre;


-- 3.2 Cantidad total recolectada por cada punto de acopio en un periodo
SELECT
    p.nombre AS punto,
    SUM(e.peso_kg) AS total_kg
FROM entrega e
INNER JOIN punto_acopio p
    ON e.id_punto = p.id_punto
WHERE e.fecha BETWEEN '2026-12-01' AND '2026-12-31'
GROUP BY p.nombre
ORDER BY p.nombre;


-- =====================================================================
-- PROBLEMA 4: Controlar el estado de las entregas y registrar retiros
-- =====================================================================

-- 4.1 Consultar entregas disponibles para realizar un retiro
SELECT
    e.id_entrega,
    e.fecha,
    e.peso_kg,
    e.responsable,
    p.nombre AS punto,
    m.nombre AS material
FROM entrega e
INNER JOIN punto_acopio p
    ON e.id_punto = p.id_punto
INNER JOIN tipo_material m
    ON e.id_tipo = m.id_tipo
WHERE e.estado = 'almacenado'
AND e.id_retiro IS NULL
ORDER BY e.fecha DESC;


-- 4.2 Comprobar que las entregas seleccionadas todavía estén disponibles
SELECT id_entrega
FROM entrega
WHERE id_entrega IN (1, 2)
AND estado = 'almacenado'
AND id_retiro IS NULL
FOR UPDATE;


-- 4.3 Registrar un retiro
INSERT INTO retiro (fecha_retiro, destino, id_usuario)
VALUES ('2026-12-09', 'Destino de ejemplo', 1);


-- 4.4 Actualizar las entregas que forman parte del retiro
-- Se asigna el ID del retiro y se cambia el estado.
UPDATE entrega
SET estado = 'retirado',
    id_retiro = 1
WHERE id_entrega IN (1, 2)
AND estado = 'almacenado'
AND id_retiro IS NULL;


-- 4.5 Consultar el historial de retiros
-- Incluye el usuario que registró el retiro y el peso total.
SELECT
    r.id_retiro,
    r.fecha_retiro,
    r.destino,
    u.nombre AS responsable,
    COUNT(e.id_entrega) AS cantidad_entregas,
    COALESCE(SUM(e.peso_kg), 0) AS peso_total
FROM retiro r
INNER JOIN usuario u
    ON r.id_usuario = u.id_usuario
LEFT JOIN entrega e
    ON r.id_retiro = e.id_retiro
GROUP BY
    r.id_retiro,
    r.fecha_retiro,
    r.destino,
    u.nombre
ORDER BY r.fecha_retiro DESC, r.id_retiro DESC;


-- =====================================================================
-- PROBLEMA 5: Generar reportes de cantidades recicladas por periodo
-- =====================================================================

-- 5.1 Obtener la cantidad de entregas y el peso total de un periodo
SELECT
    COUNT(*) AS cantidad_entregas,
    SUM(peso_kg) AS total_kg
FROM entrega
WHERE fecha BETWEEN '2026-12-01' AND '2026-12-31';


-- 5.2 Obtener el peso total por material durante un periodo
SELECT
    m.nombre AS material,
    SUM(e.peso_kg) AS total_kg
FROM entrega e
INNER JOIN tipo_material m
    ON e.id_tipo = m.id_tipo
WHERE e.fecha BETWEEN '2026-12-01' AND '2026-12-31'
GROUP BY m.nombre
ORDER BY m.nombre;


-- 5.3 Obtener el peso total por punto de acopio durante un periodo
SELECT
    p.nombre AS punto,
    SUM(e.peso_kg) AS total_kg
FROM entrega e
INNER JOIN punto_acopio p
    ON e.id_punto = p.id_punto
WHERE e.fecha BETWEEN '2026-12-01' AND '2026-12-31'
GROUP BY p.nombre
ORDER BY p.nombre;


-- 5.4 Obtener el peso total según el estado de las entregas
SELECT
    estado,
    SUM(peso_kg) AS total_kg
FROM entrega
WHERE fecha BETWEEN '2026-12-01' AND '2026-12-31'
GROUP BY estado
ORDER BY estado;
