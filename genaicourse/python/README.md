

---

## Topic: Decorators

Explanation:
- Decorators are a powerful way to modify the behavior of a function or class.
- They allow you to wrap another function in order to extend the behavior of the wrapped function, without permanently modifying it.
- In Python, decorators are used with the `@` symbol.

Code snippets:
```python
def my_decorator(func):
    def wrapper():
        print("Something is happening before the function is called.")
        func()
        print("Something is happening after the function is called.")
    return wrapper

@my_decorator
def say_hello():
    print("Hello!")

say_hello()
```

Snippet explanation:
- `my_decorator` defines a wrapper that adds code before and after `func()`.
- `@my_decorator` applies this wrapper to `say_hello`.
- Calling `say_hello()` now executes the wrapper.

---

## Topic: Generators

Explanation:
- Generators are a simple way to create iterators using functions.
- Instead of `return`, they use `yield` to produce a series of values.
- They are memory efficient because they yield items one at a time and only when asked, rather than storing the entire list in memory.

Code snippets:
```python
def count_up_to(n):
    count = 1
    while count <= n:
        yield count
        count += 1

counter = count_up_to(5)
for num in counter:
    print(num)

# Using next() manually
g = count_up_to(3)
print(next(g)) # 1
print(next(g)) # 2
```

Snippet explanation:
- `yield` pauses the function and saves its state.
- `next()` resumes execution from where it left off.
- Useful for processing large data streams or infinite sequences.
