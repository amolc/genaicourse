# Topic: Exception Handling

def safe_div(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return None
    finally:
        pass

class MyError(Exception):
    pass

def check_value(x):
    if x < 0:
        raise MyError("x must be non-negative")
