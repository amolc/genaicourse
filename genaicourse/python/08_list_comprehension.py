# Topic: List Comprehension

squares = [x * x for x in range(5)]
evens = [x for x in range(10) if x % 2 == 0]
pairs = [(x, y) for x in range(2) for y in range(2)]
