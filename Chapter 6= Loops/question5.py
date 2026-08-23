#WAP to find the sum of first n numbers.(using while)
n = int(input("enter a number:"))
i = 1
sum = 0
while i <= n:
    sum += i
    i += 1
print("sum of first", n, "numbers is:", sum)

#WAP to find the sum of first n numbers.(using for)
n = int(input("enter a number:"))
sum = 0
for i in range(1, n + 1):
    sum += i
print("sum of first", n, "numbers is:", sum)