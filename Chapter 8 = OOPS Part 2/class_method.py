# IT does not change in class 

# class Person:
#     name = "anonymous"

#     def changeName(self,name):
#         self.name = name

# p1 = Person()
# p1.changeName("Ayush")
# print(p1.name)
#print(Person.name)



# To make changes in class (1st method)

# class Person:
#     name = "anonymous"

#     def changeName(self,name):
#         Person.name = name

# p1 = Person()
# p1.changeName("Ayush")
# print(p1.name)
# print(Person.name)



# To make changes in class (2st method)

# class Person:
#     name = "anonymous"

#     def changeName(self,name):
#         self.__class__.name = "Ayush"

# p1 = Person()
# p1.changeName("Ayush")
# print(p1.name)
# print(Person.name)




# To make changes in class in function (1st method)

class Person:
    name = "anonymous"

    @classmethod
    def changeName(cls,name): #cks = class
        cls.name = name

p1 = Person()
p1.changeName("Ayush")
print(p1.name)
print(Person.name)
