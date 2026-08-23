#WAp to  find the factorial of n.(n is the parameter)
def print_fact(n):
    fact = 1
    for i in range(1,n+1):
        fact *= i
    print(fact)

print_fact(5)
        