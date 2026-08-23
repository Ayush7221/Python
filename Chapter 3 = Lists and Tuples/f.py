def fibonacci_less_than(n):
    fibs = []
    a = 1
    b = 1
    while a < n:
        fibs.append(a)
        c = a + b
        a = b
        b = c
    return fibs

n = int(input("Enter a number: "))
result = fibonacci_less_than(n)
print(f"Fibonacci numbers less than {n}: {result}")