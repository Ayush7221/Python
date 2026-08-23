# class Student:
#     def __init__(self,phy,chem,maths):
#         self.phy = phy
#         self.chem = chem
#         self.maths = maths
#         self.percentage = str((self.phy + self.chem + self.maths)/3) + "%"

#     def calcPercentage(self):
#         self.percentage = str((self.phy + self.chem + self.maths)/3) + "%"

# stu1 = Student(80,90,95)
# print(stu1.percentage)
# stu1.phy = 86
# print(stu1.phy)
# stu1.calcPercentage()
# print(stu1.percentage)



#Property

class Student:
    def __init__(self,phy,chem,maths):
        self.phy = phy
        self.chem = chem
        self.maths = maths
       

    @property
    def percentage(self):
        return str((self.phy + self.chem + self.maths)/3) + "%"

stu1 = Student(80,90,95)
print(stu1.percentage)
stu1.phy = 86
print(stu1.percentage)
