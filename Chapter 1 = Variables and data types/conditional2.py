"""
#single line if
food=input("food=")
eat="yes" if food=="apple" else "no"
print(eat)


food=input("food=")
print("tastey") if food=="grapes" or food=="mango"  else print("not tastey")

"""


#clever if
age=int(input("age:"))
vote=("yes","no")[age<=18]
print(vote)


sal=float(input("salary:"))
tax=sal*(0.1,0.2)[sal>=50000]
print(tax)

