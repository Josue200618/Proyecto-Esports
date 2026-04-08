-- SQL Server DDL Script para Centro de Entrenamiento de E-Sports

CREATE DATABASE ESportsDB;
GO

USE ESportsDB;
GO

-- Tabla Plataforma
CREATE TABLE Plataforma (
    id INT IDENTITY(1,1) PRIMARY KEY,
    codigo_unico VARCHAR(50) UNIQUE NOT NULL,
    nombre VARCHAR(100) NOT NULL,
    marca VARCHAR(100) NOT NULL
);

-- Tabla Juego
CREATE TABLE Juego (
    id INT IDENTITY(1,1) PRIMARY KEY,
    codigo_unico VARCHAR(50) UNIQUE NOT NULL,
    nombre VARCHAR(150) NOT NULL,
    calificacion_esrb VARCHAR(10) NOT NULL,
    estudio_desarrollador VARCHAR(150) NOT NULL,
    numero_jugadores INT NOT NULL,
    tipo VARCHAR(20) NOT NULL CHECK (tipo IN ('Físico', 'Digital')),
    existencias INT DEFAULT 0
);

-- M:N Juego y Plataforma
CREATE TABLE Juego_Plataforma (
    juego_id INT NOT NULL,
    plataforma_id INT NOT NULL,
    PRIMARY KEY(juego_id, plataforma_id),
    FOREIGN KEY (juego_id) REFERENCES Juego(id),
    FOREIGN KEY (plataforma_id) REFERENCES Plataforma(id)
);

-- Tabla Equipo
CREATE TABLE Equipo (
    id INT IDENTITY(1,1) PRIMARY KEY,
    codigo_unico VARCHAR(50) UNIQUE NOT NULL,
    nombre VARCHAR(100) NOT NULL,
    juego_id INT,
    horas_juego DECIMAL(10,2) DEFAULT 0,
    nivel INT DEFAULT 0,
    FOREIGN KEY (juego_id) REFERENCES Juego(id)
);

-- Tabla Usuario
CREATE TABLE Usuario (
    id INT IDENTITY(1,1) PRIMARY KEY,
    codigo_unico VARCHAR(50) UNIQUE NOT NULL,
    tipo_documento VARCHAR(20) NOT NULL,
    numero_documento VARCHAR(50) UNIQUE NOT NULL,
    nombre_completo VARCHAR(200) NOT NULL,
    edad INT,
    sexo VARCHAR(20),
    comuna VARCHAR(100),
    barrio VARCHAR(100),
    direccion VARCHAR(255),
    telefonos VARCHAR(255),
    redes_sociales VARCHAR(255),
    tipo_usuario VARCHAR(50) NOT NULL CHECK (tipo_usuario IN ('Entrenador', 'Atleta', 'Administrativo', 'Proveedor', 'Otro')),
    nickname VARCHAR(50) UNIQUE,
    password_hash VARCHAR(255) NOT NULL,
    padre_acudiente_id INT NULL,
    equipo_id INT NULL,
    FOREIGN KEY (padre_acudiente_id) REFERENCES Usuario(id),
    FOREIGN KEY (equipo_id) REFERENCES Equipo(id)
);

-- Tabla Trofeo
CREATE TABLE Trofeo (
    id INT IDENTITY(1,1) PRIMARY KEY,
    codigo_unico VARCHAR(50) UNIQUE NOT NULL,
    nombre VARCHAR(100) NOT NULL,
    puntos INT NOT NULL,
    juego_id INT NOT NULL,
    FOREIGN KEY (juego_id) REFERENCES Juego(id)
);

-- M:N Equipo y Trofeo
CREATE TABLE Equipo_Trofeo (
    equipo_id INT NOT NULL,
    trofeo_id INT NOT NULL,
    PRIMARY KEY(equipo_id, trofeo_id),
    FOREIGN KEY (equipo_id) REFERENCES Equipo(id),
    FOREIGN KEY (trofeo_id) REFERENCES Trofeo(id)
);

-- M:N Usuario y Trofeo
CREATE TABLE Usuario_Trofeo (
    usuario_id INT NOT NULL,
    trofeo_id INT NOT NULL,
    PRIMARY KEY(usuario_id, trofeo_id),
    FOREIGN KEY (usuario_id) REFERENCES Usuario(id),
    FOREIGN KEY (trofeo_id) REFERENCES Trofeo(id)
);

-- Tabla Consola (Hardware)
CREATE TABLE Consola (
    id INT IDENTITY(1,1) PRIMARY KEY,
    codigo_unico VARCHAR(50) UNIQUE NOT NULL,
    numero_serie VARCHAR(100) UNIQUE NOT NULL,
    nombre VARCHAR(100) NOT NULL,
    cantidad INT DEFAULT 1,
    ip_address VARCHAR(15),
    mac_utp VARCHAR(17),
    mac_wifi VARCHAR(17),
    total_controles INT DEFAULT 0
);

-- Tabla Control
CREATE TABLE ControlUnidad (
    id INT IDENTITY(1,1) PRIMARY KEY,
    codigo_unico VARCHAR(50) UNIQUE NOT NULL,
    numero_serie VARCHAR(100) UNIQUE NOT NULL,
    plataforma_id INT NOT NULL,
    tipo VARCHAR(50) NOT NULL,
    FOREIGN KEY (plataforma_id) REFERENCES Plataforma(id)
);

-- Tabla Sesion de Entrenamiento
CREATE TABLE SesionEntrenamiento (
    id INT IDENTITY(1,1) PRIMARY KEY,
    codigo_unico VARCHAR(50) UNIQUE NOT NULL,
    fecha DATE NOT NULL,
    hora_inicio TIME NOT NULL,
    hora_fin TIME NOT NULL,
    juego_id INT NOT NULL,
    arbitro_id INT NOT NULL,
    estado VARCHAR(20) DEFAULT 'Agendada' CHECK (estado IN ('Agendada', 'En Curso', 'Cancelada', 'Cerrada')),
    puntos_experiencia INT DEFAULT 0,
    motivo_cancelacion VARCHAR(255) NULL,
    FOREIGN KEY (juego_id) REFERENCES Juego(id),
    FOREIGN KEY (arbitro_id) REFERENCES Usuario(id)
);
