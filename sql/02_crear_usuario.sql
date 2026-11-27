-- 2) Creación del usuario de la aplicación
-- Debe coincidir con DB_USER y DB_PASSWORD del archivo .env.

CREATE USER IF NOT EXISTS 'Martyn'@'localhost' IDENTIFIED BY 'Martyn321';
CREATE USER IF NOT EXISTS 'Martyn'@'%' IDENTIFIED BY 'Martyn321';
