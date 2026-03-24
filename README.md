# Grupo 12

## Miembros 
- Marcos, Gerez 
- Juan, Volpe
- Brian, La Delfa
- Sol, Chilaca

## ¿De qué trata el proyecto?
Es una Aplicación Web que permite contar con la información en formato digital que contienen los diferentes procesos de trabajo de una institución de TACAs (Terapias y Actividades asistidas con Caballos). Los usuarios directos serían los integrantes del equipo de CEDICA.
La solución posee una aplicación interna de administración (para usuarios y administradores) desarrollada en Python y Flask, y un portal web desarrollado en Vue.js donde se visualizan los servicios ofrecidos por la institución. Se utiliza como base de datos PostgreSQL y MINIO (https://www.min.io/download?license=agpl&platform=windows) para la gestión de archivos y se implementa una API con los endpoints necesarios para la integración de estas dos aplicaciones.

## Para levantar el proyecto
Se hace uso de Poetry por lo tanto se requiere su instalación (https://python-poetry.org/). 
Mediante los comandos `poetry install` y `poetry init` se accede al entorno virtualizado.
Es necesario tener en un archivo `.env` en la carpeta `admin/src/web` a la misma altura que `__init__.py` con las siguientes claves:
```
db_host=<IP_DEL_HOST_DE_LA_BD>
db_port=<PUERTO_DE_LA_BD>
db_name=<NOMBRE_DB>
db_user=<USUARIO_DE_LA_DB>
db_password=<CLAVE_DE_LA_DB>
MINIO_SERVER=<IP_SERVER>
MINIO_ACCESS_KEY=<GENERAR_DESDE_MINIO>
MINIO_SECRET_KEY=<GENERAR_DESDE_MINIO>
MINIO_SECURE=False
```

### Admin
Una vez se accede al entorno virtualizado para levantar el área administrativa se hace uso del comando `flask run --debug`. Acceder a http://127.0.0.1:5000 .
<img width="1682" height="421" alt="image" src="https://github.com/user-attachments/assets/d82392ba-8643-4524-a9b0-b66791c0c9bb" />

#### Credenciales 
- System admin: 
```
4@example.com
contraseña4
```
- Administración:
```
3@example.com
contraseña3
```
- Ecuestre: 
```
1@example.com 
contraseña1 
```
- Tecnica:
```
5@example.com
contraseña5
```
### Portal público
Permite acceder el contenido que se ve en la aplicación pública, estas publicaciones se ofrecen por medio de una API a la aplicación pública/portal desde la aplicación privada/admin. Estas publicaciones pueden servir como: artículos informativos, publicaciones, notificación de eventos, etc. Se hace uso de un reCaptcha para la seguridad al momento de enviar una solicitud de contacto a la administración (https://developers.google.com/recaptcha?hl=es-419)
Dentro de la carpeta `portal` creamos el archivo: `.env` en el que colocamos lo siguiente: 
```
VITE_SITE_KEY=;<KEY_PARA_EL_CAPTCHA> #Si no se posee, eliminar este campo.
VITE_URL_API=http://localhost:5000 # Si es el backend que se usa el privado
```

En otra terminal es necesario acceder a `/portal`. Mediante el comando `npm install` se realiza la instalación de las dependencias necesarias.
Se continúa con:
```
npm run build
npm run dev
```
Acceder a: http://localhost:5173/ 
<img width="1670" height="919" alt="image" src="https://github.com/user-attachments/assets/cb34b6bc-82a1-4449-bcd4-3e8a29ca4ad9" />
<img width="1544" height="856" alt="image" src="https://github.com/user-attachments/assets/dce4e342-1337-4155-a6f0-a23ccb977936" />

