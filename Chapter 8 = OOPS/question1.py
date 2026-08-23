# Create student class that takes name and marks of 3 student as arguments in constructor.
#then create a method to print the average.
class Student:
    def __init__(self,name,marks):
        self.name = name
        self.marks = marks

    def get_avg(self):
        sum = 0
        for val in self.marks:
            sum += val
        print("Hi",self.name , "your average score is :",sum/3)

s1 = Student("Ayush Saud",[98,99,100])
s1.get_avg()
s2 = Student("Cristino Ronaldo",[96,97,98])
s2.get_avg()
s3 = Student("Virat Kohli",[95,96,97])
s3.get_avg()