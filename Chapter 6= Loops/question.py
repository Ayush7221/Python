#WAP to take a list of nyumbers removes all odd numbers from the list.
list = []
n = int(input("enter the number of elements in the list:"))
i = 0
while i < n:
    num = int(input("enter a number:"))
    list.append(num)
    i += 1

i = 0
while i < len(list):
    if list[i] % 2 != 0:
        list.pop(i)
    else:
        i += 1

print("List after removing odd numbers:", list)