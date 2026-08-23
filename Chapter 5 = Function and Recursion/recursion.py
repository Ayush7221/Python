#print n to 1 backward
# n = int(input("enter a number."))
# def show(n):
#     if (n == 0):
#         return 0
#     print(n)
#     show(n-1)
# show(n)


#factorial
n = int(input("enter a number."))
def fact(n):
    if (n == 0 or n == 1):
        return 1
    return n * fact(n-1)
print(fact(n))

