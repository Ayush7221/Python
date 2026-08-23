#WAP to find the factorial of a number.(using for)
n = int(input("enter a number:"))
fact = 1
for i in range(1, n + 1):
    fact *= i
print("factorial of", n, "is:", fact)


#WAP to find the factorial of a number.(using while)
n = int(input("enter a number:"))
fact = 1
i = 1
while i <= n:
    fact *= i
    i += 1
print("factorial of", n, "is:", fact)