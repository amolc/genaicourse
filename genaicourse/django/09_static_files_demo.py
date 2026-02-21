import sys
import django
from django.conf import settings
from django.core.management import execute_from_command_line
from django.http import HttpResponse
from django.urls import path
from django.template import Template, Context

# --- BOILERPLATE SETUP ---
if not settings.configured:
    settings.configure(
        DEBUG=True,
        SECRET_KEY='secret',
        ROOT_URLCONF=__name__,
        # Topic: Static Files Configuration
        INSTALLED_APPS=['django.contrib.staticfiles'],
        STATIC_URL='/static/',
    )
    django.setup()

# --- THE CODE (Focus here) ---

# Topic: Static Files (CSS, Images)
# In a real project, you put files in a 'static' folder.
# Here we simulate a view that renders a template using the static tag.

def static_demo(request):
    template_html = """
    {% load static %}
    <html>
    <body>
        <h1>Static Files Demo</h1>
        <p>In a real project, you would see an image here:</p>
        <!-- Example usage -->
        <img src="{% static 'images/logo.png' %}" alt="Logo">
        
        <p>Code used: <code>{% static 'images/logo.png' %}</code></p>
    </body>
    </html>
    """
    return HttpResponse(Template(template_html).render(Context()))

urlpatterns = [
    path('static-demo/', static_demo),
]

if __name__ == "__main__":
    print("Run this in your browser: http://127.0.0.1:8000/static-demo/")
    if len(sys.argv) == 1:
        sys.argv.append('runserver')
    execute_from_command_line(sys.argv)
