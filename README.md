# Blog con Django
# Blog Web - Proyecto Final Python y Django

## Descripción

Aplicación web de tipo blog desarrollada con Python y Django como proyecto final del curso de Python. Permite a los usuarios registrarse, iniciar sesión y gestionar publicaciones desde una interfaz web.

El proyecto incluye un sistema de autenticación, perfiles de usuario, gestión de publicaciones e imágenes.

## Tecnologías utilizadas

- Python
- Django
- SQLite
- HTML5
- CSS3
- Bootstrap
- Pillow
- python-decouple

## Funcionalidades principales

### Publicaciones
- Listado de publicaciones.
- Visualización del detalle de cada publicación.
- Creación de nuevas publicaciones.
- Edición y eliminación de publicaciones.
- Carga y visualización de imágenes.
- Soporte para publicaciones sin imagen.

### Usuarios
- Registro de nuevos usuarios.
- Inicio y cierre de sesión.
- Visualización y edición del perfil.
- Carga de imagen de perfil.
- Diferenciación entre usuarios autenticados y visitantes.

### Seguridad y acceso
- Protección de las rutas de creación, edición y eliminación de publicaciones.
- Protección de la edición del perfil.
- Acceso restringido a determinadas funcionalidades para usuarios no autenticados.

### Búsqueda
- Búsqueda de publicaciones por título o contenido.
- Visualización de resultados de búsqueda.
- Mensaje informativo cuando no existen coincidencias.

## Instalación y ejecución

### 1. Clonar el repositorio

git clone https://github.com/patricionisnovich-svg/entrega_blog.git

### 2. Ingresar a la carpeta del proyecto

cd entrega_blog

### 3. Crear un entorno virtual

python -m venv venv

### 4. Activar el entorno virtual

En Windows:

venv\Scripts\activate

En Linux o macOS:

source venv/bin/activate

### 5. Instalar las dependencias

pip install -r requirements.txt

### 6. Configurar las variables de entorno

Si corresponde, crear un archivo .env tomando como referencia .env.example.

### 7. Aplicar las migraciones

python manage.py migrate

### 8. Crear un superusuario (opcional)

python manage.py createsuperuser

### 9. Iniciar el servidor

python manage.py runserver

Abrir el navegador e ingresar a:

http://127.0.0.1:8000/

## Estructura del proyecto

entrega_blog/
│
├── accounts/
├── posts/
├── blog_project/
├── media/
├── manage.py
├── requirements.txt
├── .gitignore
└── README.md

## Autor

Patricio Nisnovich

Proyecto desarrollado como entrega final del curso de Python.
