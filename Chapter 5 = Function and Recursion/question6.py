#write a recursive function to calculate the sum of first n natural numbers
n = int(input("enter a number."))
def Calc_sum(n):
    if (n == 0):
        return 0
    return n + Calc_sum(n-1)
sum = Calc_sum(n)
print(sum)


