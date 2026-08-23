#wap to check if a list is   contains palindrome of elements. #use list.copy function
list1=[1,2,3,2,1]
list2=[1,2,3]
copy_list1=list1.copy()
copy_list1.reverse()

if(copy_list1==list1):
    print("panlidrmoe number")
else:
    print("not palindrome")

copy_list2=list2.copy()
copy_list2.reverse()
if(copy_list2==list2):
    print("panlidrmoe number")
else:
    print("not palindrome")
