# #INHERITANCE
#SINGLE
# class Car:
#     color="black"
#     @staticmethod
#     def start():
#         print("car started...")
#     @staticmethod
#     def stop():
#         print("car stopped...")

# class ToyotaCar(Car):
#     def __init__(self,name):
#         self.name=name
# car1=ToyotaCar("fortuner")
# car2=ToyotaCar("prius")

# print(car1.name)
# print(car1.color)
# car1.start()
# TYPES
# 1:single inheritance :single parent and child
# 2:multi level inheritance:base->child->child
# 3:multiple inheritance: one child class having more than 1 parent whose properties are inheret in it
class Car:
    color="black"
    @staticmethod
    def start():
        print("car started...")
    @staticmethod
    def stop():
        print("car stopped...")

class ToyotaCar(Car):
    def __init__(self,name):
        self.name=name
class Fortuner(ToyotaCar):
    def __init__(self,type):
        self.type=type
#ALL PROP OF TOYOTA CAR ARE IN FORTUNE CLASS -->MULTI LEVEL INHERITANCE<--     
car1=Fortuner("diesel")
car1.start()
#MULTIPLE INHERITANCE:
class A:
    varA="welcome to class A"

class B:
    varB="welcome to class B"

class C(A,B):
    varC="ahello i am class C"
c1=C()
print(c1.varC,c1.varA,c1.varB)
#                    -->SUPER METHOD<-- tO ACCESS METHOD OF parent class

class CAR:
    def __init__(self,type):
        self.type=type
    @staticmethod
    def startt():
        print("STARTED")
    @staticmethod
    def stopped():
        print("STOPEPD...")

class ToyotaComp(CAR):
    def __init__(self,name,type):
        super().__init__(type)
        self.name=name
        super().startt()

car1=ToyotaComp("ps","electric")
#print(car1.type)#-->error  I want type from car class 
#super==parent
print(car1.type)

