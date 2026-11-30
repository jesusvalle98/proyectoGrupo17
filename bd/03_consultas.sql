-- =====================================================================
-- Sistema de Gestión de Residuos Reciclables
-- 03_consultas.sql : consultas de validación (una sección por problema)
-- Motor: MySQL 8.0.16+ / MariaDB 10.2+
-- Se evidencia: filtros (WHERE / HAVING), relaciones (JOIN) y
-- funciones de agregación (SUM, COUNT, AVG, GROUP BY).
-- =====================================================================

USE reciclaje;

-- =====================================================================
-- PROBLEMA 1: Registrar puntos de acopio y tipos de materiales
-- =====================================================================

-- 1.1 Listado de puntos de acopio registrados
SELECT id_punto, nombre, direccion
FROM punto_acopio
ORDER BY nombre;

-- 1.2 Listado de tipos de materiales reciclables disponibles
SELECT id_tipo, nombre
FROM tipo_material
ORDER BY nombre;

-- 1.3 Puntos de acopio con la cantidad de entregas recibidas
--     (LEFT JOIN: incluye también puntos que aún no recibieron nada)
SELECT p.id_punto,
       p.nombre AS punto_acopio,
       COUNT(e.id_entrega) AS total_entregas
FROM punto_acopio p
LEFT JOIN entrega e ON e.id_punto = p.id_punto
GROUP BY p.id_punto, p.nombre
ORDER BY total_entregas DESC, p.nombre;

-- 1.4 Tipos de material con la cantidad de entregas registradas
SELECT t.id_tipo,
       t.nombre AS material,
       COUNT(e.id_entrega) AS total_entregas
FROM tipo_material t
LEFT JOIN entrega e ON e.id_tipo = t.id_tipo
GROUP BY t.id_tipo, t.nombre
ORDER BY t.nombre;


-- =====================================================================
-- PROBLEMA 2: Registrar entregas (peso, fecha y responsable)
-- =====================================================================

-- 2.1 Detalle de todas las entregas con punto, material y usuario que registró
SELECT e.id_entrega,
       e.fecha,
       e.responsable,
       e.peso_kg,
       p.nombre AS punto_acopio,
       t.nombre AS material,
       e.estado,
       u.nombre AS registrado_por
FROM entrega e
JOIN punto_acopio  p ON p.id_punto   = e.id_punto
JOIN tipo_material t ON t.id_tipo    = e.id_tipo
JOIN usuario       u ON u.id_usuario = e.id_usuario
ORDER BY e.fecha DESC, e.id_entrega DESC;

-- 2.2 Entregas de un responsable específico (filtro por texto)
SELECT e.fecha, e.responsable, e.peso_kg, t.nombre AS material, p.nombre AS punto_acopio
FROM entrega e
JOIN tipo_material t ON t.id_tipo  = e.id_tipo
JOIN punto_acopio  p ON p.id_punto = e.id_punto
WHERE e.responsable = 'Rosa Quispe'
ORDER BY e.fecha;

-- 2.3 Entregas pesadas (>= 100 kg)
SELECT e.id_entrega, e.fecha, e.responsable, e.peso_kg, t.nombre AS material
FROM entrega e
JOIN tipo_material t ON t.id_tipo = e.id_tipo
WHERE e.peso_kg >= 100
ORDER BY e.peso_kg DESC;

-- 2.4 Cantidad de entregas y peso total aportado por cada responsable
SELECT e.responsable,
       COUNT(*)           AS total_entregas,
       SUM(e.peso_kg)     AS total_kg,
       ROUND(AVG(e.peso_kg), 2) AS promedio_kg
FROM entrega e
GROUP BY e.responsable
ORDER BY total_kg DESC;


-- =====================================================================
-- PROBLEMA 3: Cantidades recolectadas por material o punto de acopio
-- =====================================================================

-- 3.1 Total recolectado por tipo de material
SELECT t.nombre AS material,
       COUNT(e.id_entrega) AS total_entregas,
       SUM(e.peso_kg)      AS total_kg
FROM entrega e
JOIN tipo_material t ON t.id_tipo = e.id_tipo
GROUP BY t.id_tipo, t.nombre
ORDER BY total_kg DESC;

-- 3.2 Total recolectado por punto de acopio
SELECT p.nombre AS punto_acopio,
       COUNT(e.id_entrega) AS total_entregas,
       SUM(e.peso_kg)      AS total_kg
FROM entrega e
JOIN punto_acopio p ON p.id_punto = e.id_punto
GROUP BY p.id_punto, p.nombre
ORDER BY total_kg DESC;

-- 3.3 Cruce punto de acopio x material
SELECT p.nombre AS punto_acopio,
       t.nombre AS material,
       SUM(e.peso_kg) AS total_kg
FROM entrega e
JOIN punto_acopio  p ON p.id_punto = e.id_punto
JOIN tipo_material t ON t.id_tipo  = e.id_tipo
GROUP BY p.id_punto, p.nombre, t.id_tipo, t.nombre
ORDER BY p.nombre, t.nombre;

-- 3.4 Materiales con más de 400 kg acumulados (filtro sobre agregados: HAVING)
SELECT t.nombre AS material,
       SUM(e.peso_kg) AS total_kg
FROM entrega e
JOIN tipo_material t ON t.id_tipo = e.id_tipo
GROUP BY t.id_tipo, t.nombre
HAVING SUM(e.peso_kg) > 400
ORDER BY total_kg DESC;

-- 3.5 Total de un material específico en un punto específico (filtros combinados)
SELECT p.nombre AS punto_acopio,
       t.nombre AS material,
       SUM(e.peso_kg) AS total_kg
FROM entrega e
JOIN punto_acopio  p ON p.id_punto = e.id_punto
JOIN tipo_material t ON t.id_tipo  = e.id_tipo
WHERE p.nombre = 'Acopio Mercado Rodríguez'
  AND t.nombre = 'Cartón'
GROUP BY p.id_punto, p.nombre, t.id_tipo, t.nombre;


-- =====================================================================
-- PROBLEMA 4: Estado de los materiales recolectados y su retiro
-- =====================================================================

-- 4.1 Resumen por estado (almacenado / retirado)
SELECT e.estado,
       COUNT(*)       AS total_entregas,
       SUM(e.peso_kg) AS total_kg
FROM entrega e
GROUP BY e.estado
ORDER BY e.estado;

-- 4.2 Entregas pendientes de retiro (estado 'almacenado') y días en acopio
SELECT e.id_entrega,
       e.fecha,
       p.nombre AS punto_acopio,
       t.nombre AS material,
       e.peso_kg,
       DATEDIFF(CURDATE(), e.fecha) AS dias_en_acopio
FROM entrega e
JOIN punto_acopio  p ON p.id_punto = e.id_punto
JOIN tipo_material t ON t.id_tipo  = e.id_tipo
WHERE e.estado = 'almacenado'
ORDER BY e.fecha;

-- 4.3 Stock actualmente almacenado por punto de acopio y material
SELECT p.nombre AS punto_acopio,
       t.nombre AS material,
       SUM(e.peso_kg) AS kg_almacenados
FROM entrega e
JOIN punto_acopio  p ON p.id_punto = e.id_punto
JOIN tipo_material t ON t.id_tipo  = e.id_tipo
WHERE e.estado = 'almacenado'
GROUP BY p.id_punto, p.nombre, t.id_tipo, t.nombre
ORDER BY p.nombre, t.nombre;

-- 4.4 Entregas retiradas con los datos de su retiro
SELECT e.id_entrega,
       e.fecha        AS fecha_entrega,
       t.nombre       AS material,
       e.peso_kg,
       r.id_retiro,
       r.fecha_retiro,
       r.destino,
       u.nombre       AS retiro_registrado_por
FROM entrega e
JOIN retiro        r ON r.id_retiro  = e.id_retiro
JOIN usuario       u ON u.id_usuario = r.id_usuario
JOIN tipo_material t ON t.id_tipo    = e.id_tipo
WHERE e.estado = 'retirado'
ORDER BY r.fecha_retiro, e.id_entrega;

-- 4.5 Resumen por retiro: cuántas entregas y cuántos kg salieron en cada uno
SELECT r.id_retiro,
       r.fecha_retiro,
       r.destino,
       COUNT(e.id_entrega) AS entregas_retiradas,
       SUM(e.peso_kg)      AS total_kg
FROM retiro r
JOIN entrega e ON e.id_retiro = r.id_retiro
GROUP BY r.id_retiro, r.fecha_retiro, r.destino
ORDER BY r.fecha_retiro;

-- 4.6 Control de coherencia: entregas retiradas ANTES de haber sido entregadas
--     (debe devolver 0 filas con los datos de 02_seed.sql)
SELECT e.id_entrega, e.fecha AS fecha_entrega, r.fecha_retiro
FROM entrega e
JOIN retiro r ON r.id_retiro = e.id_retiro
WHERE r.fecha_retiro < e.fecha;


-- =====================================================================
-- PROBLEMA 5: Reporte del total reciclado en un periodo
-- =====================================================================

-- 5.1 Total recolectado en un rango de fechas (octubre de 2026)
SELECT COUNT(*)       AS total_entregas,
       SUM(e.peso_kg) AS total_kg
FROM entrega e
WHERE e.fecha BETWEEN '2026-10-01' AND '2026-10-31';

-- 5.2 Total del periodo desglosado por material
SELECT t.nombre AS material,
       COUNT(e.id_entrega) AS total_entregas,
       SUM(e.peso_kg)      AS total_kg
FROM entrega e
JOIN tipo_material t ON t.id_tipo = e.id_tipo
WHERE e.fecha BETWEEN '2026-10-01' AND '2026-10-31'
GROUP BY t.id_tipo, t.nombre
ORDER BY total_kg DESC;

-- 5.3 Total del periodo desglosado por punto de acopio
SELECT p.nombre AS punto_acopio,
       COUNT(e.id_entrega) AS total_entregas,
       SUM(e.peso_kg)      AS total_kg
FROM entrega e
JOIN punto_acopio p ON p.id_punto = e.id_punto
WHERE e.fecha BETWEEN '2026-10-01' AND '2026-10-31'
GROUP BY p.id_punto, p.nombre
ORDER BY total_kg DESC;

-- 5.4 Total del periodo según estado (cuánto ya salió y cuánto sigue almacenado)
SELECT e.estado,
       SUM(e.peso_kg) AS total_kg
FROM entrega e
WHERE e.fecha BETWEEN '2026-09-01' AND '2026-11-30'
GROUP BY e.estado;

-- 5.5 Evolución mensual del total recolectado (septiembre a noviembre de 2026)
SELECT DATE_FORMAT(e.fecha, '%Y-%m') AS mes,
       COUNT(*)       AS total_entregas,
       SUM(e.peso_kg) AS total_kg
FROM entrega e
WHERE e.fecha BETWEEN '2026-09-01' AND '2026-11-30'
GROUP BY mes
ORDER BY mes;
