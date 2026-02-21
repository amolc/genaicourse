import sys
import django
from django.conf import settings
from django.db import models
from django.urls import path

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
            '__main__'
        ],
    )
    django.setup()

# --- THE CODE (Focus here) ---

# 1. Define API View
from rest_framework.decorators import api_view
from rest_framework.response import Response

@api_view(['GET'])
def api_hello(request):
    return Response({"message": "Hello, API!", "status": "success"})

# 2. URLs
urlpatterns = [
    path('api/hello/', api_hello),
]

# --- RUN SERVER ---
if __name__ == "__main__":
    print("Run this in your browser: http://127.0.0.1:8000/api/hello/")
    if len(sys.argv) == 1:
        sys.argv.append('runserver')
    from django.core.management import execute_from_command_line
    execute_from_command_line(sys.argv)
