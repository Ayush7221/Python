class Student:  
    college_name = "padmashree college" # class attribute
    def __init__(self, fullname):
        self.name = fullname #object attr > class attr 
s1 = Student("Ayush")
print(s1.name)

s2 = Student("Saud")
print(s2.name)
print(s2.college_name)



