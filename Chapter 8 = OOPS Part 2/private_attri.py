class Account:
    def __init__(self, acc_no, acc_pass):
        self.acc_no = acc_no
        self.__acc_pass = acc_pass

    def reset_pass(self):
        print(self.__acc_pass)
    
a1 = Account("123456", "password123")
print(a1.acc_no)
#print(a1.__acc_pass)  # This will raise an AttributeError because __acc_pass is a private attribute
print(a1.reset_pass())  # This will print the password because reset_pass() can access the private attribute __acc_pass