# Multi-level inheritence
class Car:
    @staticmethod
    def start():
        print("car started..")

    @staticmethod
    def stop():
        print("car stopped.")

class ToyotaCar(Car):
    def __init__(self,brand):
        self.brand = brand

class Fortuner(ToyotaCar):
    def __iniy__(self,type):
        self.type = type

car1 = Fortuner("disel")
car1.start()