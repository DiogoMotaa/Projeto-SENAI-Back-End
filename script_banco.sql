-- Criação do Banco de Dados
CREATE DATABASE IF NOT EXISTS EcoWave;
USE EcoWave;

-- Tabela de Usuários
CREATE TABLE IF NOT EXISTS Usuario (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    xp_total INT DEFAULT 0,
    nivel INT DEFAULT 1
);

-- Tabela de Localização (Praias)
CREATE TABLE IF NOT EXISTS Localizacao (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nome_praia VARCHAR(100) NOT NULL,
    dificuldade INT NOT NULL -- 1 para fácil, 2 para médio, 3 para difícil
);

-- Tabela de Registro de Coletas (Relacionamentos)
CREATE TABLE IF NOT EXISTS RegistroColeta (
    id INT AUTO_INCREMENT PRIMARY KEY,
    id_usuario INT,
    id_local INT,
    peso_lixo FLOAT NOT NULL,
    tipo_lixo VARCHAR(50) NOT NULL,
    xp_ganho INT,
    -- Chaves Estrangeiras (Fundamentais para a nota!)
    FOREIGN KEY (id_usuario) REFERENCES Usuario(id) ON DELETE CASCADE,
    FOREIGN KEY (id_local) REFERENCES Localizacao(id) ON DELETE CASCADE
);