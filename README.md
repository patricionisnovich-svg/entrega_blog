# Blog Web - Proyecto Final Python y Django

## Descripción

Aplicación web de tipo blog desarrollada con Python y Django como proyecto final del curso de Python. Permite a los usuarios registrarse, iniciar sesión y gestionar publicaciones con imagen desde una interfaz web.

## Tecnologías utilizadas

- Python 3.10 o superior
- Django 5.2
- SQLite
- HTML5, CSS3 y Bootstrap
- Pillow
- python-decouple

## Funcionalidades principales

### Publicaciones
- Listado de publicaciones (solo las que están en estado "publicado").
- Detalle de cada publicación.
- Crear, editar y eliminar publicaciones desde la interfaz web.
- Carga y visualización de imágenes.
- Las publicaciones sin imagen se muestran sin errores.

### Usuarios
- Registro, inicio y cierre de sesión.
- Perfil de usuario con edición de datos e imagen de perfil.
- Diferenciación entre usuarios autenticados y visitantes.

### Seguridad y acceso
- Crear, editar y eliminar publicaciones requiere iniciar sesión.
- Editar el perfil requiere iniciar sesión.
- Los visitantes no autenticados son redirigidos a `/accounts/login/`.

### Búsqueda
- Búsqueda de publicaciones por título o contenido.
- Mensaje informativo cuando no hay coincidencias.

## Instalación y ejecución

Requisito: Python 3.10 o superior.

1. Clonar el repositorio e ingresar a la carpeta:
   ```
   git clone https://github.com/patricionisnovich-svg/entrega_blog.git
   cd entrega_blog
   ```

2. Crear y activar el entorno virtual:
   ```
   python -m venv venv
   ```
   En Windows (PowerShell):
   ```
   .\venv\Scripts\Activate.ps1
   ```
   En Linux o macOS:
   ```
   source venv/bin/activate
   ```

3. Instalar las dependencias:
   ```
   pip install -r requirements.txt
   ```

4. Crear el archivo de variables de entorno a partir del ejemplo:
   ```
   Copy-Item .env.example .env
   ```
   En Linux o macOS: `cp .env.example .env`

   Abrir `.env` y reemplazar `SECRET_KEY` por una clave propia, que puede ser cualquier texto largo y aleatorio. Para generar una:
   ```
   python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
   ```
   Contenido del archivo:
   ```
   SECRET_KEY=tu-clave-secreta
   DEBUG=True
   ```

5. Crear la base de datos aplicando las migraciones:
   ```
   python manage.py migrate
   ```

6. (Opcional) Crear un superusuario para usar el panel de administración en `/admin/`:
   ```
   python manage.py createsuperuser
   ```

7. Iniciar el servidor:
   ```
   python manage.py runserver
   ```

8. Abrir en el navegador: http://127.0.0.1:8000/

## Cómo probar el proyecto

El repositorio no incluye `db.sqlite3` ni la carpeta `media/`: la base se crea con `migrate` y `media/` se crea sola al subir la primera imagen.

1. Registrar un usuario en `/accounts/registro/` e iniciar sesión.
2. Entrar a "Crear post", completar el formulario con una imagen y guardar con estado "publicado".
3. Ver el post en `/lista/` y abrir su detalle.
4. Editarlo y eliminarlo desde su página.
5. Crear otro post sin imagen y comprobar que se muestra bien.
6. Probar la búsqueda desde el listado.
7. Cerrar sesión e intentar abrir `/crear/`: redirige a `/accounts/login/`.

## Estructura del proyecto

```
entrega_blog/
├── accounts/          # registro, login, logout y perfil
├── posts/             # publicaciones, templates y archivos estáticos
├── blog_project/      # configuración del proyecto
├── manage.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Autor

Patricio Nisnovich

Proyecto desarrollado como entrega final del curso de Python.
