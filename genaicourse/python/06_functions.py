# Topic: Functions

def add(a, b=0):
    return a + b

def greet(*names, prefix="Hello"):
    return [f"{prefix}, {n}!" for n in names]

def config(**kwargs):
    return kwargs
