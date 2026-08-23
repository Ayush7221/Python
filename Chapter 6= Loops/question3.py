# search for a number x in this tuple using loop
nums = (1,4,9,16,36,49,64,81,100)
x = int(input("Enter a number:"))
i = 0
for el in nums:
    if(el == x):
        print("number found at index",i)
        break
    i += 1
    
    