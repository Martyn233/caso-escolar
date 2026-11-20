PROYECTO DE BACKEND DE GESTION ESCOLAR


.env 
SECRET_KEY='django-insecure-i0#h1dbb&njf3&12@a1bcc(mg)h%a9okr-r%_e=!dy@n9c)^rw'

NAME='caso_escolar'
USER='Martyn'
PASSWORD='Martyn321'
HOST='localhost'
PORT='3306'

sql
create database caso_escolar; 

CREATE USER 'Martyn'@'%' IDENTIFIED BY '123456789';
CREATE USER 'Martyn'@'localhost' IDENTIFIED BY '123456789';

GRANT ALL PRIVILEGES ON caso_escolar.* TO 'Martyn'@'%';
GRANT ALL PRIVILEGES ON caso_escolar.* TO 'Martyn'@'localhost';

FLUSH PRIVILEGES;