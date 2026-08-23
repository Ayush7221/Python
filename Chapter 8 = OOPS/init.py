# #init function(constructor)
# class Student:
#     name = "Ayush"
       #default constructors
#     def __init__(self):
#         print(self) 
#         print("adding new student in database.")

# s1 = Student("Ayush")
# print(s1) # this and self have same location (object)



class Student:  
      
    #parameterized constructors
         # its is a parameter
    def __init__(self, fullname):
        #it create new one
        self.name = fullname
s1 = Student("Ayush")
print(s1.name)

s2 = Student("Saud")
print(s2.name)


