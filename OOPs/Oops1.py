#oops
# #1-procedural 2- functions:decrease redundancy increase reusability
# #3- objectr oriented programming
# #CLASS is blueprint for creating objs
# class student:
#     name="samina"#mem var
#     #creating objects or instances
# s1=student() #s1 object
# print(s1.name)
class Car:
    #default
    def __init__(self):#self point to obj 
       
        print("adding a car")
    #parametarized
    def __init__(self,fullname="blue",brand="mercedes"):#self point to obj 
        self.color=fullname#attributes
        self.brand=brand
        print(self)
        print("adding a car")

car1=Car()
print(car1.color)
print(car1.brand)
car2=Car("black","bmw")
print(car2.color,"\n",car2.brand)
# print(car1.color)
# print(car1.brand)
#INIT FUN()
#auto constructor is called when obj is created this func is called Init-func()
