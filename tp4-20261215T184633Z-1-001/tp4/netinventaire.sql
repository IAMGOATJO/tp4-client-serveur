-- NetInventaire : base de référence pour les TP 4 à 9 (à exécuter sur VM1)
-- sudo mariadb < tp4/netinventaire.sql
SET NAMES utf8mb4;
CREATE DATABASE IF NOT EXISTS netinventaire CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE netinventaire;

CREATE TABLE IF NOT EXISTS equipements (
  id          INT AUTO_INCREMENT PRIMARY KEY,
  nom         VARCHAR(50) NOT NULL,
  type        VARCHAR(30) NOT NULL,
  adresse_ip  VARCHAR(15) NOT NULL UNIQUE,
  site        VARCHAR(50) NOT NULL,
  date_ajout  TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

INSERT IGNORE INTO equipements (nom, type, adresse_ip, site) VALUES
  ('SW-CORE-01',  'Commutateur',  '10.0.0.2',    'Dakar'),
  ('RTR-EDGE-01', 'Routeur',      '10.0.0.1',    'Dakar'),
  ('AP-BIB-03',   'Borne Wi-Fi',  '10.0.20.13',  'Thiès'),
  ('FW-DMZ-01',   'Pare-feu',     '10.0.0.254',  'Saint-Louis'),
  ('SW-ACC-07',   'Commutateur',  '10.0.30.7',   'Diamniadio'),
  ('RTR-THS-01',  'Routeur',      '10.0.20.1',   'Thiès');

-- Compte de l'application : utilisable UNIQUEMENT depuis le serveur d'application (VM2)
CREATE USER IF NOT EXISTS 'netinv_app'@'192.168.56.12' IDENTIFIED BY 'NetInv@2026';
GRANT SELECT, INSERT, UPDATE, DELETE ON netinventaire.* TO 'netinv_app'@'192.168.56.12';
FLUSH PRIVILEGES;
