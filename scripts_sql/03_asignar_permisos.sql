-- 3) Asignación de permisos al usuario de la aplicación
-- Solo sobre la base caso_escolar: Django necesita crear y modificar tablas (migraciones)
-- y leer/escribir datos.

GRANT ALL PRIVILEGES ON caso_escolar.* TO 'Martyn'@'localhost';
GRANT ALL PRIVILEGES ON caso_escolar.* TO 'Martyn'@'%';

FLUSH PRIVILEGES;
