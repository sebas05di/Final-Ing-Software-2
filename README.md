# Nike Elite Store

![Python](https://img.shields.io/badge/Python-3.13-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Django](https://img.shields.io/badge/Django-5.2.10-092E20?style=for-the-badge&logo=django&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-Database-003B57?style=for-the-badge&logo=sqlite&logoColor=white)
![Jazzmin](https://img.shields.io/badge/Django_Jazzmin-Admin-111827?style=for-the-badge)
![Status](https://img.shields.io/badge/Estado-Funcional-success?style=for-the-badge)

Proyecto final de Ingenieria de Software II desarrollado con Django. La aplicacion permite administrar productos tipo tenis Nike desde el panel administrativo y mostrarlos en una pagina publica con diseno responsive.

## Descripcion

Nike Elite Store es una aplicacion web de inventario enfocada en productos Nike destacados. El proyecto usa Django como framework principal, SQLite como base de datos local y Django Jazzmin para mejorar la apariencia del panel administrativo.

El sistema permite registrar, editar, eliminar, buscar y filtrar productos. Cada producto tiene codigo, nombre, categoria, precio, descripcion, URL de imagen, enlace oficial, estado destacado y fecha de creacion.

## Funcionalidades

- Pagina publica con catalogo de productos destacados.
- Panel administrativo personalizado con Django Jazzmin.
- CRUD completo de productos desde `/admin/`.
- Busqueda por codigo o nombre del producto.
- Filtros por categoria y estado destacado.
- Vista previa de imagen dentro del panel admin.
- Comando personalizado para cargar productos Nike de ejemplo.
- Diseno responsive para escritorio y dispositivos moviles.
- Archivo `.gitignore` configurado para GitHub.

## Tecnologias usadas

- Python 3.13
- Django 5.2.10
- Django Jazzmin 3.0.4
- SQLite
- HTML5
- CSS3
- Git y GitHub

## Estructura del proyecto

```text
nike-django-inventario/
|-- inventario/
|   |-- management/
|   |   `-- commands/
|   |       `-- cargar_productos.py
|   |-- migrations/
|   |   `-- 0001_initial.py
|   |-- static/
|   |   `-- css/
|   |       `-- admin.css
|   |-- templates/
|   |   `-- inventario/
|   |       `-- productos.html
|   |-- admin.py
|   |-- apps.py
|   |-- models.py
|   |-- urls.py
|   `-- views.py
|-- inventario_project/
|   |-- settings.py
|   |-- urls.py
|   |-- asgi.py
|   `-- wsgi.py
|-- .gitignore
|-- manage.py
|-- README.md
`-- requirements.txt
```

## Modelo principal

El modelo `Producto` representa cada tenis o producto registrado en el inventario.

Campos principales:

- `codigo`: codigo unico del producto.
- `nombre`: nombre comercial del producto.
- `categoria`: categoria seleccionada mediante choices.
- `precio`: precio del producto.
- `descripcion`: descripcion del producto.
- `imagen_url`: enlace de imagen real del producto.
- `enlace_oficial`: enlace oficial de Nike.
- `destacado`: indica si aparece en la pagina publica.
- `fecha_creacion`: fecha automatica de registro.

Categorias disponibles:

- Electronica
- Computacion
- Accesorios
- Audio
- Calzado deportivo

## Instalacion

Clona el repositorio:

```bash
git clone https://github.com/TU_USUARIO/TU_REPOSITORIO.git
```

Entra a la carpeta del proyecto:

```bash
cd nike-django-inventario
```

Crea un entorno virtual:

```bash
python -m venv venv
```

Activa el entorno virtual en Windows:

```bash
venv\Scripts\activate
```

Instala las dependencias:

```bash
pip install -r requirements.txt
```

Ejecuta las migraciones:

```bash
python manage.py migrate
```

Carga productos Nike de ejemplo:

```bash
python manage.py cargar_productos
```

Crea un superusuario para entrar al panel admin:

```bash
python manage.py createsuperuser
```

Inicia el servidor:

```bash
python manage.py runserver
```

## Rutas principales

Pagina publica:

```text
http://127.0.0.1:8000/
```

Panel administrativo:

```text
http://127.0.0.1:8000/admin/
```

Lista de productos en admin:

```text
http://127.0.0.1:8000/admin/inventario/producto/
```

## Como funciona

La pagina publica obtiene desde SQLite los productos marcados como destacados y los muestra en tarjetas visuales. Cada tarjeta presenta imagen, nombre, descripcion, categoria, precio y enlace oficial.

El panel admin permite gestionar la informacion del inventario. Desde ahi se pueden agregar nuevos productos, editar los existentes, cambiar precios, actualizar imagenes, marcar productos como destacados y eliminar registros.

El comando `cargar_productos` inserta productos Nike iniciales para probar el sistema rapidamente. Este comando usa `update_or_create`, por lo que se puede ejecutar varias veces sin duplicar productos.

## Personalizacion del admin

El panel administrativo fue configurado con Jazzmin:

- Marca del sitio: `Nike Elite`
- Titulo del admin: `Nike Elite Store`
- Tema visual: `cosmo`
- Tema oscuro disponible: `darkly`
- Icono personalizado para productos
- CSS propio en `inventario/static/css/admin.css`

Tambien se ajusto el formulario de productos para que se vea mas limpio, sin pestanas confusas y con campos mejor alineados.

## Gitignore

El proyecto incluye `.gitignore` para evitar subir archivos innecesarios a GitHub:

```text
venv/
db.sqlite3
__pycache__/
*.pyc
.env
.vscode/
.idea/
media/
staticfiles/
*.log
```

## Comandos para subir a GitHub

Inicializa Git:

```bash
git init
```

Agrega los archivos:

```bash
git add .
```

Crea el commit:

```bash
git commit -m "Proyecto final IS Nike Elite Store"
```

Cambia la rama principal a `main`:

```bash
git branch -M main
```

Agrega el repositorio remoto:

```bash
git remote add origin https://github.com/TU_USUARIO/TU_REPOSITORIO.git
```

Sube el proyecto:

```bash
git push -u origin main
```

## Que se hizo en el proyecto

Se creo un proyecto Django funcional llamado `inventario_project` y una aplicacion llamada `inventario`. Se implemento el modelo `Producto`, se configuro el panel administrativo con Jazzmin y se agrego una pagina publica para mostrar los tenis Nike destacados.

Tambien se creo una migracion inicial, un comando para cargar productos de ejemplo, estilos personalizados para el admin, plantilla HTML responsive, archivo `requirements.txt`, archivo `.gitignore` y documentacion completa para ejecutar y subir el proyecto a GitHub.

## Estado del proyecto

El proyecto fue probado localmente con:

```bash
python manage.py check
python manage.py migrate
python manage.py cargar_productos
python manage.py runserver
```

Resultado: aplicacion funcional, admin disponible y productos cargados correctamente.

## Autor

Proyecto academico para Ingenieria de Software II.
