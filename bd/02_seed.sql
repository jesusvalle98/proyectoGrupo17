-- =====================================================================
-- Sistema de Gestión de Residuos Reciclables
-- 02_seed.sql : datos de prueba
-- =====================================================================

USE reciclaje;

-- ---------------------------------------------------------------------
-- 1) Usuarios (quienes operan el sistema y se autentican con JWT)
--    password_hash: hashes reales generados con werkzeug.security
--    (generate_password_hash). Contraseña de prueba para TODOS: Reciclaje2026
--    Verificar en Flask con check_password_hash(hash, password).
-- ---------------------------------------------------------------------
INSERT INTO usuario (id_usuario, nombre, email, password_hash, rol) VALUES
(1, 'Gabriela Mamani Condori', 'gabriela.mamani@reciclaje.bo', 'scrypt:32768:8:1$KVabRrMOVPmJTln4$5fc4267f7ae31b3210e908c57a00061b418109a662067c68d4ed7df5d0298f40e33dde424e8b69c707a73df5904b935e2df1b0e5349b6ee1fdb34f0637014ea8', 'admin'),
(2, 'Diego Quispe Flores',     'diego.quispe@reciclaje.bo',    'scrypt:32768:8:1$Trua9X0GobMUPGxB$8edd802ff2ed810c9c7ba157837da79219c23aa4db825bf5c6a0b122851b8fbe8c87b6d9828fc6c204fccb2ed4c62d638e578cdf4a22b47daca7ba322477bb12', 'operador'),
(3, 'Valeria Choque Apaza',    'valeria.choque@reciclaje.bo',  'scrypt:32768:8:1$o4gYn4izFQq1Vc9b$157895a462b0320aa72df16f6f4790d95adacafcf0f732f81b90bd5529b31c719d8780e6d9e3a2f48774b743b5a1fbf8ea36b63140be1d9497be19fb15d1100b', 'operador'),
(4, 'Marco Villca Rojas',      'marco.villca@reciclaje.bo',    'scrypt:32768:8:1$F8J4dGACcZPZwuJL$b3760bf1096dd4ee4630ab161d91794913f56355fe8f4429387d2ee79d021dabe9a57b6587a089d377dcf002326e7dfaf4d8aa81228af17b4983a232a69d8cb5', 'operador');

-- ---------------------------------------------------------------------
-- 2) Puntos de acopio (zonas de La Paz)
-- ---------------------------------------------------------------------
INSERT INTO punto_acopio (id_punto, nombre, direccion) VALUES
(1, 'Acopio Plaza Avaroa',        'Av. 20 de Octubre esq. Av. Ecuador, Sopocachi'),
(2, 'Acopio Mercado Rodríguez',   'Calle Figueroa esq. Calle Rodríguez, Zona Central'),
(3, 'Acopio Calacoto',            'Calle 21 de Calacoto, Zona Sur'),
(4, 'Acopio Plaza Villarroel',    'Av. Busch, Plaza Villarroel, Miraflores'),
(5, 'Acopio Campus UMSA',         'Av. Héroes del Acre, Campus Universitario, Cota Cota'),
(6, 'Acopio Obrajes',             'Av. Hernando Siles, Obrajes');

-- ---------------------------------------------------------------------
-- 3) Tipos de material reciclable
-- ---------------------------------------------------------------------
INSERT INTO tipo_material (id_tipo, nombre) VALUES
(1, 'Papel'),
(2, 'Plástico'),
(3, 'Vidrio'),
(4, 'Cartón');

-- ---------------------------------------------------------------------
-- 4) Retiros (salidas de material hacia plantas o asociaciones)
-- ---------------------------------------------------------------------
INSERT INTO retiro (id_retiro, fecha_retiro, destino, id_usuario) VALUES
(1, '2026-10-10', 'Planta de acopio Senkata, El Alto',                1),
(2, '2026-10-24', 'Asociación de recicladores Villa Fátima, La Paz',  2),
(3, '2026-11-07', 'Planta de acopio Senkata, El Alto',                1),
(4, '2026-11-14', 'Centro de transformación Achachicala, La Paz',     3);

-- ---------------------------------------------------------------------
-- 5) Entregas
--    - estado 'retirado'   -> id_retiro NOT NULL (fecha de entrega <= fecha del retiro)
--    - estado 'almacenado' -> id_retiro NULL
-- ---------------------------------------------------------------------
INSERT INTO entrega (id_entrega, fecha, responsable, peso_kg, estado, id_punto, id_tipo, id_retiro, id_usuario) VALUES
-- Retiro 1 (10-oct-2026)
(1,  '2026-09-22', 'Carlos Mamani',  45.50,  'retirado',   1, 2, 1,    2),
(2,  '2026-09-25', 'Rosa Quispe',    120.00, 'retirado',   2, 4, 1,    2),
(3,  '2026-09-29', 'Juan Choque',    80.25,  'retirado',   3, 3, 1,    3),
(4,  '2026-10-02', 'María Condori',  35.75,  'retirado',   4, 1, 1,    3),
(5,  '2026-10-06', 'Luis Apaza',     60.00,  'retirado',   5, 2, 1,    4),
-- Retiro 2 (24-oct-2026)
(6,  '2026-10-09', 'Carlos Mamani',  52.30,  'retirado',   1, 1, 2,    2),
(7,  '2026-10-13', 'Rosa Quispe',    150.80, 'retirado',   2, 4, 2,    2),
(8,  '2026-10-16', 'Elena Flores',   95.40,  'retirado',   6, 3, 2,    4),
(9,  '2026-10-20', 'Juan Choque',    48.60,  'retirado',   3, 2, 2,    3),
(10, '2026-10-22', 'Sofía Villca',   70.10,  'retirado',   5, 1, 2,    4),
-- Retiro 3 (07-nov-2026)
(11, '2026-10-26', 'María Condori',  41.20,  'retirado',   4, 2, 3,    3),
(12, '2026-10-29', 'Luis Apaza',     88.90,  'retirado',   5, 4, 3,    4),
(13, '2026-11-02', 'Carlos Mamani',  66.00,  'retirado',   1, 3, 3,    2),
(14, '2026-11-05', 'Elena Flores',   55.45,  'retirado',   6, 1, 3,    4),
-- Retiro 4 (14-nov-2026)
(15, '2026-11-08', 'Rosa Quispe',    135.70, 'retirado',   2, 4, 4,    2),
(16, '2026-11-10', 'Juan Choque',    72.80,  'retirado',   3, 2, 4,    3),
(17, '2026-11-12', 'Sofía Villca',   38.15,  'retirado',   5, 3, 4,    4),
-- Aún almacenadas (sin retiro)
(18, '2026-11-15', 'María Condori',  44.90,  'almacenado', 4, 3, NULL, 3),
(19, '2026-11-17', 'Carlos Mamani',  58.25,  'almacenado', 1, 2, NULL, 2),
(20, '2026-11-18', 'Rosa Quispe',    110.00, 'almacenado', 2, 1, NULL, 2),
(21, '2026-11-20', 'Elena Flores',   63.70,  'almacenado', 6, 4, NULL, 4),
(22, '2026-11-21', 'Luis Apaza',     90.35,  'almacenado', 5, 2, NULL, 4),
(23, '2026-11-23', 'Juan Choque',    52.00,  'almacenado', 3, 4, NULL, 3),
(24, '2026-11-24', 'Sofía Villca',   29.80,  'almacenado', 5, 1, NULL, 4);
