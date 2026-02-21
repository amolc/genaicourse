import sys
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
    )

# --- THE CODE (Focus here) ---

# Topic: Templates (HTML with Django)
def hello_name(request):
    # HTML Template
    template_html = """
    <html>
    <body>
        <h1>Hello, {{ name }}!</h1>
    </body>
    </html>
    """
    
    # Create Template object
    template = Template(template_html)
    
    # Topic: Passing Data to Templates
    context = Context({'name': 'Alice'})
    
    # Render
    return HttpResponse(template.render(context))

urlpatterns = [
    path('greet/', hello_name),
]

# --- RUN SERVER ---
if __name__ == "__main__":
    print("Run this in your browser: http://127.0.0.1:8000/greet/")
    if len(sys.argv) == 1:
        sys.argv.append('runserver')
    execute_from_command_line(sys.argv)
