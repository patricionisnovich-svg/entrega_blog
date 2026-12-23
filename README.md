# Blog Web - Proyecto Final Python y Django

## Descripción

Aplicación web de tipo blog desarrollada con Python y Django como proyecto final del curso de Python. Permite a los usuarios registrarse, iniciar sesión y gestionar publicaciones desde una interfaz web.

El proyecto incluye un sistema de autenticación, perfiles de usuario, gestión de publicaciones e imágenes, y búsqueda de contenido.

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

Para ejecutar el proyecto localmente, seguir los siguientes pasos.

### 1. Clonar el repositorio

```bash
git clone https://github.com/patricionisnovich-svg/entrega_blog.git
```

Ingresar a la carpeta del proyecto:

```bash
cd entrega_blog
```

### 2. Crear un entorno virtual

```bash
python -m venv venv
```

### 3. Activar el entorno virtual

En Windows:

```bash
venv\Scripts\activate
```

En Linux o macOS:

```bash
source venv/bin/activate
```

### 4. Instalar las dependencias

```bash
pip install -r requirements.txt
```

### 5. Configurar las variables de entorno

Si el proyecto utiliza variables de entorno, crear un archivo `.env` en la raíz del proyecto tomando como referencia `.env.example`.

Completar las variables necesarias para ejecutar la aplicación.

### 6. Aplicar las migraciones

```bash
python manage.py migrate
```

### 7. Crear un superusuario (opcional)

Para acceder al panel administrativo de Django:

```bash
python manage.py createsuperuser
```

### 8. Iniciar el servidor

```bash
python manage.py runserver
```

Abrir el navegador e ingresar a:

http://127.0.0.1:8000/

## Estructura del proyecto

```text
entrega_blog/
│
├── accounts/
│   ├── migrations/
│   ├── templates/
│   ├── models.py
│   ├── views.py
│   └── urls.py
│
├── posts/
│   ├── migrations/
│   ├── templates/
│   ├── models.py
│   ├── views.py
│   └── urls.py
│
├── blog_project/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
├── media/
├── manage.py
├── requirements.txt
├── .gitignore
├── .env.example
└── README.md
```

## Autor

**Patricio Nisnovich**

Proyecto desarrollado como entrega final del curso de Python.

