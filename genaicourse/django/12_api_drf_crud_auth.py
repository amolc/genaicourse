import sys
import django
from django.conf import settings
from django.urls import path, include
from rest_framework import serializers, viewsets, routers
from django.db import models

# --- BOILERPLATE SETUP ---
if not settings.configured:
    settings.configure(
        DEBUG=True,
        SECRET_KEY='secret',
        ROOT_URLCONF=__name__,
        DATABASES={'default': {'ENGINE': 'django.db.backends.sqlite3', 'NAME': ':memory:'}},
        INSTALLED_APPS=[
            'django.contrib.auth',
            'django.contrib.contenttypes',
            'rest_framework',
            'rest_framework.authtoken', # Topic: Token Authentication
            '__main__'
        ],
        REST_FRAMEWORK={
            'DEFAULT_AUTHENTICATION_CLASSES': [
                'rest_framework.authentication.TokenAuthentication',
            ]
        }
    )
    django.setup()

# --- THE CODE (Focus here) ---

# Model
class Item(models.Model):
    name = models.CharField(max_length=100)

# Topic: Creating Serializers
class ItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = Item
        fields = ['id', 'name']

# Topic: Creating CRUD API (ViewSets)
class ItemViewSet(viewsets.ModelViewSet):
    queryset = Item.objects.all()
    serializer_class = ItemSerializer

# Router
router = routers.DefaultRouter()
router.register(r'items', ItemViewSet)

urlpatterns = [
    path('api/', include(router.urls)),
]

# Create Table
from django.db import connection
with connection.schema_editor() as schema_editor:
    schema_editor.create_model(Item)

if __name__ == "__main__":
    print("--- API CRUD Demo ---")
    print("Endpoints available:")
    print("  GET    /api/items/")
    print("  POST   /api/items/")
    print("  GET    /api/items/{id}/")
    print("  PUT    /api/items/{id}/")
    print("  DELETE /api/items/{id}/")
    
    if len(sys.argv) == 1:
        sys.argv.append('runserver')
    from django.core.management import execute_from_command_line
    execute_from_command_line(sys.argv)
