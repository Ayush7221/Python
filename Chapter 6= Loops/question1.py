#print number from 1 to 100 using while loop.
# i = 1
# while i <=100 :
#     print(i)
#     i += 1


#print number from 100 to 1 using while loop.
# i = 100
# while i >=1 :
#     print(i)
#     i -= 1



# print multipliciation table of a number n.
# n = int(input("enter a number:"))
# i = 1
# while i<=10 :
#     print(i*n)
#     i += 1

# print the given list
# nums = [1,4,9,16,25,36,49,64,81,100]
# idx = 0
# while idx < len(nums) :
#     print(nums[idx])
#     idx += 1

nums = [1,4,9,16,25,36,49,64,81,100]
x = int(input("enter a number:"))
i = 0
while i<len(nums) :
    if(nums[i]==x):
        print("found at index:",i)
    else:
        print("finding..")
    i += 1