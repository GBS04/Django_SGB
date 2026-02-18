# Django_SGB - Blog MVT

Proyecto Django con patrón MVT que incluye herencia de plantillas, 3 modelos y formularios de búsqueda e inserción.

## Requisitos Cumplidos

✅ Herencia HTML (`blog/templates/blog/base.html`)  
✅ 3 modelos: `post`, `autor`, `categoria` (`blog/models.py`)  
✅ Formularios para insertar datos en cada modelo (`blog/forms.py`)  
✅ Formulario de búsqueda en BD (`blog/views.py` - `post_list`)  

## Instalación y Ejecución

Desde la carpeta `CursoPython/Django_SGB`:

```bash
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Luego abre `http://127.0.0.1:8000/` en tu navegador.

## Orden de Prueba

### 1. Crear Datos (Formularios de Inserción)

- **Crear Autor**: `http://127.0.0.1:8000/autor/crear/` → rellenar nombre y email
- **Crear Categoría**: `http://127.0.0.1:8000/categoria/crear/` → rellenar nombre y descripción
- **Crear Post**: `http://127.0.0.1:8000/post/crear/` → título, contenido, seleccionar autor y categoría

### 2. Ver Lista de Posts (con Búsqueda)

- **Inicio**: `http://127.0.0.1:8000/` → lista todos los posts con opciones de búsqueda
  - Buscar por **título/contenido**: escribe en campo "Buscar"
  - Buscar por **autor**: escribe en campo "Autor"
  - Buscar por **categoría**: escribe en campo "Categoria"
  - Combina los campos para filtrar más precisamente

### 3. Ver Detalle de un Post

- Haz clic en el **título de cualquier post** en la lista → abre página con contenido completo, autor y categoría

### 4. Admin Django

- `http://127.0.0.1:8000/admin/` → ingresa con usuario creado en `createsuperuser`
- Gestiona posts, autores y categorías desde el panel

## Estructura de Archivos

```
blog/
  models.py          → post, autor, categoria
  views.py           → post_list (con búsqueda), crear_post/autor/categoria, post_detalle
  forms.py           → Formularios para insertar y buscar
  urls.py            → Rutas de la app
  admin.py           → Registros para el admin
  templates/blog/
    base.html        → Template base con herencia
    post_list.html   → Lista de posts + formulario de búsqueda
    post_detail.html → Detalle completo de un post
    post_form.html   → Formulario para crear/editar post
    author_form.html → Formulario para crear/editar autor
    category_form.html → Formulario para crear/editar categoría
```

## Rutas Disponibles

| Ruta | Descripción |
|------|-------------|
| `/` | Lista de posts + búsqueda |
| `/post/<id>/` | Detalle de un post |
| `/post/crear/` | Crear nuevo post |
| `/autor/crear/` | Crear nuevo autor |
| `/categoria/crear/` | Crear nueva categoría |
| `/admin/` | Panel de administración |
