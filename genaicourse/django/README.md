# Django Fundamentals (Basic Level)

## Topic: What is Django?

Explanation:
- Django is a high-level Python web framework that encourages rapid development and clean, pragmatic design.
- It follows the "Batteries Included" philosophy, meaning it comes with many built-in features like authentication, an admin panel, and an ORM.

Code snippets:
```python
# No code snippet for this concept.
print("Django is a web framework for perfectionists with deadlines.")
```

Snippet explanation:
- Django simplifies web development by handling common tasks so you can focus on writing your app.

---

## Topic: Why use Django?

Explanation:
- **Fast**: Designed to help developers take applications from concept to completion as quickly as possible.
- **Secure**: Helps developers avoid many common security mistakes (SQL injection, XSS, CSRF).
- **Scalable**: Used by some of the busiest sites on the Web (Instagram, Pinterest).
- **Versatile**: Can build anything from content management systems to social networks.

Code snippets:
```python
# Django security middleware handles many threats automatically
MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    # ...
]
```

Snippet explanation:
- This configuration in `settings.py` shows how Django includes security features by default.

---

## Topic: Installing Django

Explanation:
- Django is installed via pip, the Python package manager.
- It is recommended to use a virtual environment to manage dependencies.

Code snippets:
```bash
pip install django
python -m django --version
```

Snippet explanation:
- Installs the latest version of Django and verifies the installation by checking the version.

---

## Topic: Creating a Django Project

Explanation:
- A "project" is the container for your web application settings and configuration.
- Use the `django-admin` command to start a new project.

Code snippets:
```bash
django-admin startproject myproject
cd myproject
```

Snippet explanation:
- Creates a new directory `myproject` containing the initial project structure and enters the directory.

---

## Topic: Project Folder Structure

Explanation:
- `manage.py`: A command-line utility for interacting with the project.
- `settings.py`: Configuration for the project (database, apps, middleware).
- `urls.py`: The URL declarations (table of contents) for the site.
- `wsgi.py` / `asgi.py`: Entry points for web servers to serve the project.

Code snippets:
```text
myproject/
    manage.py
    myproject/
        __init__.py
        settings.py
        urls.py
        wsgi.py
```

Snippet explanation:
- This is the default structure created by `startproject`.

---

## Topic: Creating an App

Explanation:
- A project can contain multiple "apps". An app is a web application that does something (e.g., a blog, a poll).
- Apps are created using `startapp`.

Code snippets:
```bash
python manage.py startapp myapp
```

Snippet explanation:
- Creates a folder `myapp` with files like `views.py`, `models.py`, and `admin.py`.
- Remember to add `'myapp'` to `INSTALLED_APPS` in `settings.py`.

---

## Topic: Running the Server

Explanation:
- Django includes a lightweight web server for development.
- It automatically reloads when code changes.

Code snippets:
```bash
python manage.py runserver
```

Snippet explanation:
- Starts the development server at `http://127.0.0.1:8000/`.

---

## Topic: URLs (Routing)

Explanation:
- URLs map web requests to views.
- You define URL patterns in `urls.py`.

Code snippets:
```python
# myapp/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('hello/', views.hello_world, name='hello'),
]
```

Snippet explanation:
- Maps the URL `/hello/` to the python function `hello_world` in `views.py`.

---

## Topic: Views (Function-Based Views)

Explanation:
- A view is a Python function that takes a web request and returns a web response.
- It handles the logic of your application.

Code snippets:
```python
# myapp/views.py
from django.http import HttpResponse

def hello_world(request):
    return HttpResponse("Hello, Django!")
```

Snippet explanation:
- Takes the `request` object and returns an `HttpResponse` object containing the text "Hello, Django!".

---

## Topic: Templates (HTML with Django)

Explanation:
- Templates allow you to separate the design (HTML) from the logic (Python).
- Django's template language (DTL) allows dynamic data insertion.

Code snippets:
```html
<!-- templates/hello.html -->
<html>
<body>
    <h1>Hello, {{ name }}!</h1>
</body>
</html>
```

Snippet explanation:
- `{{ name }}` is a variable placeholder that will be replaced with data passed from the view.

---

## Topic: Passing Data to Templates

Explanation:
- Views pass a dictionary of data (context) to the template.
- The `render` function combines the request, template, and context.

Code snippets:
```python
# myapp/views.py
from django.shortcuts import render

def hello_name(request):
    context = {'name': 'Alice'}
    return render(request, 'hello.html', context)
```

Snippet explanation:
- Loads `hello.html` and replaces `{{ name }}` with `'Alice'`.

---

## Topic: Static Files (CSS, Images)

Explanation:
- Static files are files that don't change (CSS, JavaScript, Images).
- Django serves them from a `static` directory during development.

Code snippets:
```html
{% load static %}
<img src="{% static 'images/logo.png' %}" alt="Logo">
```

Snippet explanation:
- `{% load static %}` loads the static tag library.
- `{% static ... %}` generates the correct URL for the file.

---

## Topic: Forms in Django

Explanation:
- Django forms handle HTML form rendering and data validation.
- Define a form class inheriting from `forms.Form`.

Code snippets:
```python
# myapp/forms.py
from django import forms

class ContactForm(forms.Form):
    subject = forms.CharField(max_length=100)
    message = forms.CharField(widget=forms.Textarea)
```

Snippet explanation:
- Creates a form with a subject text input and a message text area. Django handles validation automatically.

---

## Topic: Admin Panel

Explanation:
- Django provides a built-in admin interface to manage data.
- It reads metadata from your models to provide a quick, model-centric interface.

Code snippets:
```bash
python manage.py createsuperuser
```

Snippet explanation:
- Creates an admin account. Access the panel at `/admin/` after running the server.

---

## Topic: Django Request–Response Cycle

Explanation:
- 1. Request comes in (URL).
- 2. Django matches URL to a View.
- 3. View processes logic (maybe queries Database).
- 4. View renders a Template.
- 5. Response is sent back to the browser.

Code snippets:
```python
# Conceptual flow
# Browser -> URL -> View -> Model/Template -> Response -> Browser
```

Snippet explanation:
- Understanding this cycle is key to debugging and building Django apps.

---

## Topic: Basic Authentication (Login & Logout)

Explanation:
- Django provides built-in views and forms for authentication.
- Use `django.contrib.auth`.

Code snippets:
```python
# urls.py
from django.contrib.auth import views as auth_views

path('login/', auth_views.LoginView.as_view(), name='login'),
path('logout/', auth_views.LogoutView.as_view(), name='logout'),
```

Snippet explanation:
- Uses Django's pre-built views to handle login and logout functionality without writing custom logic.

---

# Database Integration (Using ORM)

## Topic: What is ORM?

Explanation:
- Object-Relational Mapping (ORM) allows you to interact with the database using Python code instead of SQL.
- You define data models as Python classes.

Code snippets:
```python
# SQL: SELECT * FROM users WHERE name = 'Alice';
# ORM: User.objects.filter(name='Alice')
```

Snippet explanation:
- Shows how Python code translates to database queries.

---

## Topic: Creating Models

Explanation:
- A model is the single, definitive source of truth about your data.
- It contains the essential fields and behaviors of the data you’re storing.

Code snippets:
```python
# myapp/models.py
from django.db import models

class Product(models.Model):
    name = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=10, decimal_places=2)
```

Snippet explanation:
- Defines a `Product` table with `name` and `price` columns.

---

## Topic: Model Fields

Explanation:
- Fields specify the data type (text, number, date) and validation rules.
- Common fields: `CharField`, `IntegerField`, `DateField`, `BooleanField`, `EmailField`.

Code snippets:
```python
is_active = models.BooleanField(default=True)
created_at = models.DateTimeField(auto_now_add=True)
```

Snippet explanation:
- `BooleanField` stores true/false. `DateTimeField` stores date and time, automatically set on creation.

---

## Topic: Migrations

Explanation:
- Migrations are Django's way of propagating changes you make to your models into your database schema.
- `makemigrations`: Creates new migrations based on model changes.
- `migrate`: Applies migrations to the database.

Code snippets:
```bash
python manage.py makemigrations
python manage.py migrate
```

Snippet explanation:
- First command prepares the SQL commands; second command executes them.

---

## Topic: Creating Data (Insert)

Explanation:
- Create an instance of the model class and call `.save()`.

Code snippets:
```python
p = Product(name="Laptop", price=999.99)
p.save()
# Or shorthand:
Product.objects.create(name="Mouse", price=25.00)
```

Snippet explanation:
- Inserts a new row into the Product table.

---

## Topic: Reading Data (Select)

Explanation:
- Use `Model.objects` manager to retrieve data.
- `all()` returns all records. `get()` returns a single record.

Code snippets:
```python
products = Product.objects.all()
one_product = Product.objects.get(id=1)
```

Snippet explanation:
- Fetches all products or a specific product by ID.

---

## Topic: Updating Data

Explanation:
- Retrieve the object, change its attributes, and call `save()`.

Code snippets:
```python
p = Product.objects.get(id=1)
p.price = 899.99
p.save()
```

Snippet explanation:
- Updates the price of the product with ID 1 in the database.

---

## Topic: Deleting Data

Explanation:
- Retrieve the object and call `.delete()`.

Code snippets:
```python
p = Product.objects.get(id=1)
p.delete()
```

Snippet explanation:
- Removes the record from the database.

---

## Topic: Filtering Data

Explanation:
- Use `.filter()` to retrieve a subset of data matching conditions.
- Can chain filters and use lookups (e.g., `__gt` for greater than).

Code snippets:
```python
cheap_items = Product.objects.filter(price__lt=50)
matches = Product.objects.filter(name__startswith="L")
```

Snippet explanation:
- Finds products cheaper than 50 or starting with "L".

---

## Topic: Relationships (ForeignKey)

Explanation:
- Defines a many-to-one relationship.
- Used when one model belongs to another (e.g., a Comment belongs to a Post).

Code snippets:
```python
class Category(models.Model):
    name = models.CharField(max_length=50)

class Product(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
```

Snippet explanation:
- Links Product to Category. If a Category is deleted, its Products are also deleted (`CASCADE`).

---

## Topic: Many-to-Many Relationship

Explanation:
- Used when multiple records in one table relate to multiple records in another (e.g., Tags on Posts).

Code snippets:
```python
class Tag(models.Model):
    name = models.CharField(max_length=30)

class Post(models.Model):
    tags = models.ManyToManyField(Tag)
```

Snippet explanation:
- A post can have many tags, and a tag can be on many posts.

---

## Topic: Connecting Django to SQLite / MySQL

Explanation:
- Configured in `settings.py` under `DATABASES`.
- SQLite is default. For MySQL, install `mysqlclient` and update settings.

Code snippets:
```python
# settings.py
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}
```

Snippet explanation:
- Default configuration for SQLite. Changing engine and name connects to other databases.

---

# API Development (Basic Level)

## Topic: What is REST API?

Explanation:
- REST (Representational State Transfer) is an architectural style for designing networked applications.
- APIs (Application Programming Interfaces) allow different software systems to communicate.

Code snippets:
```json
// Example JSON Response
{
    "id": 1,
    "name": "Laptop",
    "price": 999.99
}
```

Snippet explanation:
- APIs typically exchange data in JSON format.

---

## Topic: HTTP Methods (GET, POST, PUT, DELETE)

Explanation:
- **GET**: Retrieve data.
- **POST**: Create new data.
- **PUT**: Update existing data (full update).
- **DELETE**: Remove data.

Code snippets:
```python
# GET /api/products/  -> List products
# POST /api/products/ -> Create product
```

Snippet explanation:
- These methods map to CRUD operations.

---

## Topic: Installing Django REST Framework

Explanation:
- DRF is a powerful toolkit for building Web APIs in Django.

Code snippets:
```bash
pip install djangorestframework
# Add 'rest_framework' to INSTALLED_APPS in settings.py
```

Snippet explanation:
- Enables DRF features in your project.

---

## Topic: Creating Serializers

Explanation:
- Serializers convert complex data types (like QuerySets and Model instances) into native Python datatypes (JSON).

Code snippets:
```python
from rest_framework import serializers
from .models import Product

class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = '__all__'
```

Snippet explanation:
- Automatically creates a serializer for the Product model including all fields.

---

## Topic: Creating Simple API View

Explanation:
- Use `@api_view` decorator to create function-based API views.

Code snippets:
```python
from rest_framework.decorators import api_view
from rest_framework.response import Response

@api_view(['GET'])
def api_root(request):
    return Response({"message": "Hello, API!"})
```

Snippet explanation:
- Handles a GET request and returns a JSON response.

---

## Topic: Creating CRUD API

Explanation:
- Combine ViewSets and Routers for rapid API development, or write views manually.

Code snippets:
```python
@api_view(['GET', 'POST'])
def product_list(request):
    if request.method == 'GET':
        products = Product.objects.all()
        serializer = ProductSerializer(products, many=True)
        return Response(serializer.data)
```

Snippet explanation:
- A view that handles listing all products (GET) or creating a new one (POST logic would be added).

---

## Topic: JSON Response

Explanation:
- Django's `JsonResponse` or DRF's `Response` object returns data as JSON.

Code snippets:
```python
from django.http import JsonResponse

def simple_api(request):
    data = {"status": "ok", "count": 10}
    return JsonResponse(data)
```

Snippet explanation:
- Converts the Python dictionary `data` into a JSON string response.

---

## Topic: Testing API using Postman

Explanation:
- Postman is a popular tool for testing APIs.
- You can send requests (GET, POST, etc.) to your local server URL (e.g., `http://127.0.0.1:8000/api/products/`) and inspect the response.

Code snippets:
```text
Method: GET
URL: http://127.0.0.1:8000/api/products/
Body: None
```

Snippet explanation:
- Example configuration for a Postman request.

---

## Topic: Basic Token Authentication

Explanation:
- Token authentication uses a simple token-based HTTP Authentication scheme.
- Clients include the token in the `Authorization` HTTP header.

Code snippets:
```python
# settings.py
REST_FRAMEWORK = {
    'DEFAULT_AUTHENTICATION_CLASSES': [
        'rest_framework.authentication.TokenAuthentication',
    ],
}
```

Snippet explanation:
- Configures DRF to check for tokens. The client sends header: `Authorization: Token 9944b09199c62bcf9418ad846dd0e4bbdfc6ee4b`.
