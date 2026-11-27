-- 2) Creación del usuario de la aplicación
-- Debe coincidir con DB_USER y DB_PASSWORD del archivo .env.
-- Reemplaza CAMBIAR_POR_DB_PASSWORD por el valor de DB_PASSWORD antes de ejecutarlo.

CREATE USER IF NOT EXISTS 'Martyn'@'localhost' IDENTIFIED BY 'CAMBIAR_POR_DB_PASSWORD';
CREATE USER IF NOT EXISTS 'Martyn'@'%' IDENTIFIED BY 'CAMBIAR_POR_DB_PASSWORD';
