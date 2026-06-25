# Documentación del Proyecto

## 1. Motor de Base de Datos Utilizado

El proyecto utiliza **SQLite 3** como motor de base de datos principal para el entorno de desarrollo actual.

### Detalle técnico

En el archivo `settings.py`, el diccionario `DATABASES` apunta a:

```python
"ENGINE": "django.db.backends.sqlite3"
```

Los datos se almacenan en un archivo local llamado `db.sqlite3`, ubicado en la raíz del proyecto.

> **Nota sobre dependencias:**  
> Aunque en los requerimientos del proyecto se incluye la librería `psycopg2-binary` (utilizada para conectarse a PostgreSQL), la configuración actualmente activa sigue utilizando **SQLite**.

---

## 2. Descripción del Modelo de Datos

El sistema cuenta con una aplicación llamada **tienda**, encargada de gestionar el catálogo de productos.

### Entidad: `Producto`

Representa los artículos disponibles en la tienda o catálogo.

| Campo | Tipo de dato (Django) | Tipo en Base de Datos | Descripción |
|-------|------------------------|-----------------------|-------------|
| `id` | `AutoField` (Implícito) | Entero (PK) | Identificador único y autoincremental del producto. |
| `nombre` | `CharField(max_length=100)` | `VARCHAR(100)` | Nombre comercial del producto. Obligatorio. |
| `autor` | `CharField(max_length=100)` | `VARCHAR(100)` | Creador, diseñador o autor del producto. Obligatorio. |
| `precio` | `IntegerField()` | `INTEGER` | Costo numérico del producto. Obligatorio. |
| `imagen` | `ImageField` | `VARCHAR` / `TEXT` | Ruta del archivo de imagen almacenado en `productos/`. Opcional (`blank=True`, `null=True`). |
| `descripcion` | `TextField()` | `TEXT` | Descripción detallada del producto. Opcional (`blank=True`, `null=True`). |

---

## 3. Rutas Principales del Módulo de Administración

El proyecto maneja la administración desde dos frentes:

- Panel de Administración nativo de Django.
- Módulo de gestión (CRUD) de la aplicación **tienda**.

### A. Panel de Administración Global (Django Admin)

| Ruta | Descripción |
|------|-------------|
| `/admin/` | Punto de entrada al panel de administración de Django para gestionar usuarios, permisos y modelos registrados. |

### B. Módulo de Administración Interno (`tienda`)

| Ruta | Descripción |
|------|-------------|
| `/` o `/tienda/` | Vista principal o catálogo (`views.index`). |
| `/tienda/productos/` | Lista general de productos (`views.lista_productos`). |
| `/tienda/crear/` | Formulario para crear un nuevo producto (`views.crear_producto`). |
| `/tienda/actualizar/<int:id>/` | Formulario para editar un producto según su identificador (`views.actualizar_producto`). |
| `/tienda/borrar/<int:id>/` | Elimina un producto específico (`views.borrar_producto`). |

> **Nota:**  
> El proyecto también declara la ruta `/pasarela/`, destinada a la aplicación encargada de pagos o transacciones, aunque sus submódulos no se describen en esta documentación.

---

## 4. Pasos para Ejecutar el Proyecto

Para levantar el entorno de desarrollo desde cero, se siguen los siguientes pasos desde la terminal.

### Paso 1. Crear y activar un entorno virtual (Recomendado)

```bash
python -m venv venv #Crear entorno virtual
```

```bash
source venv/bin/activate #Levantar entorno virtual
```

### Paso 2. Instalar las dependencias

```bash
pip install Django #Instalación django
```

```bash
pip install psycopg2-binary #Conector hacia la Base de Datos
```

```bash
pip install Pillow #Libreria para el manejo de imagenes
```


### Paso 3. Crear archivo requirements.txt

```bash
pip freeze > requirements.txt
```

### Paso 4. Crear proyecto Django

```bash
django-admin startproject config .
```

### Paso 5. Crear APP

```bash
python manage.py startapp tienda
```

### Paso 6. Registrar la aplicación en Settings

* Ve al archivo config/settings.py, localiza la lista INSTALLED_APPS y agrega tu aplicación.

```bash
INSTALLED_APPS = [
    # ... aplicaciones por defecto de django ...
    'tienda',
]
```

### Paso 7. Configurar URLs del Proyecto (Enrutar)
* Ir al archivo config/urls.py e incluir las URLs de la aplicación tienda utilizando include:

```bash
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.split),
    path('tienda/', include('tienda.urls')),  # Enruta hacia las urls de la app
]
```

### Paso 8. Crear archivo urls.py en la app (tienda)
* Crea el archivo tienda/urls.py, importa path y el archivo views de la app.

```bash
from django.urls import path
from . import views

urlpatterns = [
    path('productos/', views.lista_productos, name='lista_productos'),
]
```

### Paso 9. Crear Modelo (Clase)
* Ir al archivo tienda/models.py y crear la clase. Al ser una clase/modelo, se define en singular.

```bash
from django.db import models

class Producto(models.Model):
    nombre = models.CharField(max_length=100)
    precio = models.IntegerField()

    def __str__(self):
        return self.nombre
```

### Paso 10. Migrar Base de Datos
* Ir al archivo tienda/models.py y crear la clase. Al ser una clase/modelo, se define en singular.

```bash
python manage.py makemigrations
```

```bash
python manage.py migrate
```

### Paso 11. Armar archivo views.py
* Importa el modelo y define las funciones. HttpResponse o render representarán la respuesta entregada por el servidor.

```bash
from django.shortcuts import render
from .models import Producto

def lista_productos(request):
    # 'productos' es una variable que guarda el QuerySet con todos los objetos
    productos = Producto.objects.all()
    
    # El contexto es un diccionario para pasar los datos a la plantilla
    contexto = {
        'productos': productos
    }
    
    # El return devuelve un render que necesita: el request, la ruta del HTML y el contexto
    return render(request, 'tienda/lista_productos.html', contexto)
```

### Paso 11. Crear carpetas de Plantillas (Templates) y archivo HTML
* Finalmente, dentro de la app tienda, crea la estructura de directorios de la siguiente forma: tienda/templates/tienda/lista_productos.html.

Para iterar y mostrar los productos en el HTML, se utiliza el tag de plantilla ({% for %}):

```bash
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <title>Lista de Productos</title>
</head>
<body>
    <h1>Nuestros Productos</h1>
    <ul>
        {% for producto in productos %}
            <li>{{ producto.nombre }} - ${{ producto.precio }}</li>
        {% empty %}
            <li>No hay productos disponibles.</li>
        {% endfor %}
    </ul>
</body>
</html>
```






