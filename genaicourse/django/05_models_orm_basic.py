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

# Topic: Creating Models
class Product(models.Model):
    name = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return f"{self.name} (${self.price})"

# Helper to create table (Ignore this, usually 'migrate' does this)
from django.db import connection
with connection.schema_editor() as schema_editor:
    schema_editor.create_model(Product)

# Topic: Creating Data (Insert)
print("--- INSERT ---")
p = Product(name="Laptop", price=999.99)
p.save()
Product.objects.create(name="Mouse", price=25.00)

# Topic: Reading Data (Select)
print("\n--- SELECT ---")
products = Product.objects.all()
print(f"All products: {list(products)}")

one_product = Product.objects.get(name="Laptop")
print(f"One product: {one_product}")
