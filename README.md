# Blog con Django

Blog web hecho con Django como entrega final del curso de Python. Permite crear, ver, editar y eliminar posts con imagen, y tiene registro e inicio de sesión de usuarios.

## Cómo ejecutar el proyecto

1. Clonar el repositorio y entrar a la carpeta:
   ```
   git clone https://github.com/patricionisnovich-svg/entrega_blog
   cd entrega_blog
   ```
2. Crear y activar el entorno virtual:
   ```
   python -m venv venv
   .\venv\Scripts\Activate.ps1
   ```
   En Linux o macOS: `source venv/bin/activate`
3. Instalar las dependencias:
   ```
   pip install -r requirements.txt
   ```
4. Crear la base de datos:
   ```
   python manage.py migrate
   ```
5. Iniciar el servidor:
   ```
   python manage.py runserver
   ```
6. Abrir `http://127.0.0.1:8000/` en el navegador.

## Operaciones CRUD disponibles

- **Crear:** menú "Crear post" (formulario con título, contenido, autor, estado e imagen).
- **Leer:** "Posts" muestra el listado, y al tocar un título se abre el detalle del post.
- **Actualizar:** desde el detalle del post se puede editar.
- **Eliminar:** desde el detalle del post, con una pantalla de confirmación.

El listado y el detalle son públicos. Crear, editar y eliminar requieren iniciar sesión.

## App accounts: registro, login y perfil

La app `accounts` maneja los usuarios del blog:

- **Registro:** formulario para crear una cuenta nueva.
- **Login y logout:** inicio y cierre de sesión con el sistema de autenticación de Django.
- **Perfil:** cada usuario tiene un perfil asociado. Se crea automáticamente al registrarse un usuario nuevo.
- **Rutas protegidas:** si se intenta entrar a `/crear/`, o editar o eliminar un post sin estar logueado, se redirige a `/accounts/login/`.

## Manejo de imágenes

- El modelo `Post` tiene un campo `imagen` (`ImageField`) que guarda los archivos en `media/posts/`.
- En `settings.py` se configuró:
  ```python
  MEDIA_URL = '/media/'
  MEDIA_ROOT = BASE_DIR / 'media'
  ```
- En `blog_project/urls.py` se agregó la ruta para servir los archivos subidos mientras `DEBUG = True`.
- Si un post no tiene imagen, se muestra una imagen por defecto que está en `posts/static/posts/img/default-post.png`.

## Dependencias nuevas

- **Pillow:** necesaria para que Django maneje el campo `ImageField`. Está incluida en `requirements.txt`.

## Cómo probar el proyecto

**Registro, login y perfil**
1. Entrar a la página de registro y crear un usuario nuevo.
2. Iniciar sesión con ese usuario.
3. Verificar que el perfil del usuario existe, sin haberlo creado a mano.

**Seguridad**
1. Cerrar sesión.
2. Intentar abrir `http://127.0.0.1:8000/crear/`: tiene que redirigir a `/accounts/login/`.
3. Intentar editar o eliminar un post desde su URL: la redirección es la misma.

**Carga de imágenes**
1. Con la sesión iniciada, entrar a "Crear post".
2. Completar el formulario y elegir una imagen.
3. Guardar y abrir el post desde el listado: se muestra la imagen subida.
4. Crear otro post sin imagen: se muestra la imagen por defecto.
5. Verificar que el archivo subido aparezca en la carpeta `media/posts/`.
