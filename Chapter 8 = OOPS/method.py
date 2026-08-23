class Student:  
    college_name = "padmashree college" # class attribute
    def __init__(self, fullname):
        self.name = fullname #object attr > class attr 
    def welcome(self):
        print("Welcome Student")

s1 = Student("Ayush")
s1.welcome()


