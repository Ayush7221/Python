#WAP to print the elements of a list in a single line. (list is the parameter)
nums = [0,1,2,3,4,5,6,7,8,9]
cities = ["Kathandui", "Lalitpur","Bhakatapur"]

# print full list
def print_lists(list):
    print(list)

print_lists(nums)
print_lists(cities)

# print element of list

def print_element(list):
    for item in list:
        print(item,end = " ")

print_element(nums)
print_element(cities)