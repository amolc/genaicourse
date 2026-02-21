# Topic: Decorators
# Decorators allow you to modify the behavior of a function or class.
# They are often used for logging, access control, instrumentation, etc.

# 1. Defining a decorator
def my_decorator(func):
    """
    A simple decorator that prints before and after the function runs.
    """
    def wrapper():
        print("Something is happening before the function is called.")
        func()
        print("Something is happening after the function is called.")
    return wrapper

# 2. Applying the decorator using @ syntax
@my_decorator
def say_hello():
    print("Hello!")

# 3. Decorator with arguments (Advanced)
def repeat(num_times):
    def decorator_repeat(func):
        def wrapper(*args, **kwargs):
            for _ in range(num_times):
                result = func(*args, **kwargs)
            return result
        return wrapper
    return decorator_repeat

@repeat(num_times=3)
def greet(name):
    print(f"Hello {name}")

if __name__ == "__main__":
    print("--- Basic Decorator ---")
    say_hello()
    
    print("\n--- Decorator with Arguments ---")
    greet("World")
