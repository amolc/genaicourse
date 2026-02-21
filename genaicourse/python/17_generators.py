# Topic: Generators
# Generators are functions that return an iterator that yields a stream of values.
# They allow you to declare a function that behaves like an iterator.

# 1. Simple Generator
def count_up_to(n):
    """
    Yields numbers from 1 to n.
    """
    count = 1
    while count <= n:
        yield count
        count += 1

# 2. Generator for infinite sequence (Fibonacci)
def fibonacci():
    """
    Yields infinite Fibonacci sequence.
    """
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b

if __name__ == "__main__":
    print("--- Simple Generator (count_up_to) ---")
    counter = count_up_to(5)
    
    # Iterating over the generator
    for num in counter:
        print(num)

    print("\n--- Manual Iteration (next) ---")
    # You can also use next() manually
    g = count_up_to(3)
    print(f"1st value: {next(g)}")
    print(f"2nd value: {next(g)}")
    print(f"3rd value: {next(g)}")
    # print(next(g)) # This would raise StopIteration

    print("\n--- Infinite Generator (Fibonacci) ---")
    fib = fibonacci()
    print("First 10 Fibonacci numbers:")
    for _ in range(10):
        print(next(fib), end=" ")
    print() # Newline
