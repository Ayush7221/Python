#WAP to enter marks of 3 subject from the user and store them in a dictionary.start with an empty dictionary & add one by one.
#use subject name as key and marks as value

marks = {}
x = int(input("enter phy marks:"))
marks.update({"phy":x})
y = int(input("enter chem marks:"))
marks.update({"chem":y})
z = int(input("enter math marks:"))
marks.update({"math":z})
print(marks)