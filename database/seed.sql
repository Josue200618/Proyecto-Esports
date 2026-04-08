-- SQL Server Seed Script para Centro de Entrenamiento de E-Sports
USE ESportsDB;
GO

-- 1. Plataforma
INSERT INTO Plataforma (codigo_unico, nombre, marca) VALUES
('PLT-001', 'PlayStation 5', 'Sony'),
('PLT-002', 'Xbox Series X', 'Microsoft'),
('PLT-003', 'PC Gaming', 'Custom/Various'),
('PLT-004', 'Nintendo Switch', 'Nintendo'),
('PLT-005', 'Meta Quest 3', 'Meta');

-- 2. Juego
INSERT INTO Juego (codigo_unico, nombre, calificacion_esrb, estudio_desarrollador, numero_jugadores, tipo, existencias) VALUES
('JGO-001', 'League of Legends', 'T', 'Riot Games', 10, 'Digital', 100),
('JGO-002', 'Valorant', 'T', 'Riot Games', 10, 'Digital', 100),
('JGO-003', 'Super Smash Bros Ultimate', 'E10+', 'Nintendo', 8, 'Físico', 10),
('JGO-004', 'FC 24', 'E', 'EA Sports', 4, 'Físico', 20),
('JGO-005', 'Rocket League', 'E', 'Psyonix', 8, 'Digital', 50);

-- Asociar Juegos y Plataformas
INSERT INTO Juego_Plataforma (juego_id, plataforma_id) VALUES
(1, 3), (2, 3), (3, 4), (4, 1), (4, 2), (5, 1), (5, 2), (5, 3);

-- 3. Equipo
INSERT INTO Equipo (codigo_unico, nombre, juego_id, horas_juego, nivel) VALUES
('EQP-001', 'Medellin Titans', 1, 120.5, 5),
('EQP-002', 'Antioquia Shooters', 2, 85.0, 3),
('EQP-003', 'Smash Bros Club', 3, 40.0, 1),
('EQP-004', 'FC Masters', 4, 200.0, 8),
('EQP-005', 'Rocket Pilots', 5, 60.0, 2);

-- 4. Usuario (Atletas, Entrenadores, etc)
INSERT INTO Usuario (codigo_unico, tipo_documento, numero_documento, nombre_completo, edad, sexo, tipo_usuario, nickname, password_hash, equipo_id) VALUES
('USR-001', 'CC', '10001', 'Carlos Restrepo', 22, 'M', 'Atleta', 'CarlS', 'hash1', 1),
('USR-002', 'CC', '10002', 'Maria Lopez', 20, 'F', 'Atleta', 'MariLo', 'hash2', 1),
('USR-003', 'CC', '10003', 'Andres Perez', 25, 'M', 'Entrenador', 'AndyCoach', 'hash3', 1),
('USR-004', 'TI', '20001', 'Felipe Gomez', 16, 'M', 'Atleta', 'PipeG', 'hash4', 4),
('USR-005', 'CC', '10005', 'Diana Jimenez', 28, 'F', 'Administrativo', 'DianAdmin', 'hash5', NULL);

-- 5. Trofeo
INSERT INTO Trofeo (codigo_unico, nombre, puntos, juego_id) VALUES
('TRF-001', 'Torneo Local LoL 2025', 100, 1),
('TRF-002', 'Pentakill Valorant', 50, 2),
('TRF-003', 'Campeon Regional Smash', 150, 3),
('TRF-004', 'Liga FC 24 Medellin', 200, 4),
('TRF-005', 'Global Elite Rocket', 500, 5);

-- Asociar Trofeos a Equipo
INSERT INTO Equipo_Trofeo (equipo_id, trofeo_id) VALUES
(1, 1), (3, 3), (4, 4);

-- Asociar Trofeos a Usuario
INSERT INTO Usuario_Trofeo (usuario_id, trofeo_id) VALUES
(1, 1), (2, 1), (4, 4);

-- 6. Consola
INSERT INTO Consola (codigo_unico, numero_serie, nombre, cantidad, ip_address, mac_utp, mac_wifi, total_controles) VALUES
('CNS-001', 'PS5-1111', 'PS5 Station 1', 1, '192.168.1.10', '00-14-22-01-23-45', '00-14-22-01-23-46', 4),
('CNS-002', 'PS5-2222', 'PS5 Station 2', 1, '192.168.1.11', '00-14-22-01-23-47', '00-14-22-01-23-48', 4),
('CNS-003', 'XBS-1111', 'Xbox Station 1', 1, '192.168.1.20', '00-14-22-01-23-50', '00-14-22-01-23-51', 2),
('CNS-004', 'PCG-1111', 'PC Gamer 1', 1, '192.168.1.30', '00-14-22-01-23-60', '00-14-22-01-23-61', 2),
('CNS-005', 'NSW-1111', 'Switch Station 1', 1, '192.168.1.40', '00-14-22-01-23-70', '00-14-22-01-23-71', 8);

-- 7. Control
INSERT INTO ControlUnidad (codigo_unico, numero_serie, plataforma_id, tipo) VALUES
('CTL-001', 'DS-001', 1, 'Mando'),
('CTL-002', 'DS-002', 1, 'Mando'),
('CTL-003', 'XB-001', 2, 'Mando'),
('CTL-004', 'KBD-001', 3, 'Teclado Mecanico'),
('CTL-005', 'MSE-001', 3, 'Mouse Gamer');

-- 8. SesionEntrenamiento
INSERT INTO SesionEntrenamiento (codigo_unico, fecha, hora_inicio, hora_fin, juego_id, arbitro_id, estado, puntos_experiencia) VALUES
('SES-001', '2026-04-10', '14:00', '16:00', 1, 5, 'Agendada', 0),
('SES-002', '2026-04-11', '16:00', '18:00', 4, 5, 'Agendada', 0),
('SES-003', '2026-04-01', '10:00', '12:00', 1, 5, 'Cerrada', 20),
('SES-004', '2026-04-02', '18:00', '20:00', 5, 5, 'Cancelada', 0),
('SES-005', '2026-04-08', '08:00', '10:00', 3, 5, 'Cerrada', 15);
