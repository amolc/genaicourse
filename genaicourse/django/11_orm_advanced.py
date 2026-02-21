import sys
import django
from django.conf import settings
from django.db import models

# --- BOILERPLATE SETUP ---
if not settings.configured:
    settings.configure(
        DATABASES={'default': {'ENGINE': 'django.db.backends.sqlite3', 'NAME': ':memory:'}},
        INSTALLED_APPS=['__main__'],
    )
    django.setup()

# --- THE CODE (Focus here) ---

# Topic: Many-to-Many Relationship
class Tag(models.Model):
    name = models.CharField(max_length=50)
    def __repr__(self): return self.name

class Post(models.Model):
    title = models.CharField(max_length=100)
    # A post can have many tags, a tag can be on many posts
    tags = models.ManyToManyField(Tag)
    
    def __repr__(self): return self.title

# Topic: Connecting to MySQL (Example Configuration)
# DATABASES = {
#     'default': {
#         'ENGINE': 'django.db.backends.mysql',
#         'NAME': 'my_database',
#         'USER': 'my_user',
#         'PASSWORD': 'my_password',
#         'HOST': 'localhost',
#         'PORT': '3306',
#     }
# }

# Topic: Migrations (Conceptual)
# In a real project, you run:
# python manage.py makemigrations
# python manage.py migrate

# Create Tables (Manual simulation of migrate)
from django.db import connection
with connection.schema_editor() as schema_editor:
    schema_editor.create_model(Tag)
    schema_editor.create_model(Post)
    # M2M creates a hidden intermediate table, handled automatically by Django in real migrations
    # Here we might need to manually create it if using schema_editor directly for M2M, 
    # but for simplicity we'll skip complex M2M schema creation in this single-file demo 
    # and just show the model definition which is the key learning point.

print("--- Many-to-Many Demo (Model Definition) ---")
print("Models defined: Post, Tag")
print("Post has 'tags = models.ManyToManyField(Tag)'")
