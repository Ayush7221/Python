# to print whether the given number is  odd or even using function.
a = int(input("enter a number."))
def odd_even(n):
    if(n%2==0):
        print(n,"is a even number.")
    else:
        print(n,"is a odd number.")

odd_even(a)
