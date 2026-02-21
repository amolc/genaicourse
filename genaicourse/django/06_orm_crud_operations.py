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

class Product(models.Model):
    name = models.CharField(max_length=100)
    price = models.FloatField()

    def __repr__(self):
        return f"<Product: {self.name}, {self.price}>"

# Create Table
from django.db import connection
with connection.schema_editor() as schema_editor:
    schema_editor.create_model(Product)

def run_crud_demo():
    # 1. CREATE
    print("--- 1. CREATE ---")
    Product.objects.create(name="Pen", price=1.50)
    Product.objects.create(name="Notebook", price=5.00)
    print("Created Pen and Notebook.")

    # 2. READ
    print("\n--- 2. READ ---")
    all_items = Product.objects.all()
    print(f"All items: {list(all_items)}")
    
    # Filter
    cheap_items = Product.objects.filter(price__lt=2.00)
    print(f"Cheap items (< $2): {list(cheap_items)}")

    # 3. UPDATE
    print("\n--- 3. UPDATE ---")
    p = Product.objects.get(name="Notebook")
    p.price = 4.50
    p.save()
    print(f"Updated Notebook price to: {p.price}")

    # 4. DELETE
    print("\n--- 4. DELETE ---")
    p = Product.objects.get(name="Pen")
    p.delete()
    print("Deleted Pen.")
    print(f"Remaining items: {list(Product.objects.all())}")

if __name__ == "__main__":
    run_crud_demo()
