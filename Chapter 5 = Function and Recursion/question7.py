#write a recursive function to print all element in a list.(Hint:use list and index as parameter)
nums = [1,2,3,4,5,6,7,8,9,10]
def element(list,idx = 0):
    if (idx == len(list)):
        return 
    print(list[idx])
    element(list,idx+1)
element(nums)

