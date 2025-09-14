#operator overloading
#like print(1+2),print("apna"+"college"),([1,2,3]+[4,5,6])merge plus doing diff functions
#implicit overloading: print(type("apna"))in string class each string is an object
class Complex:
    def __init__(self,real,img):#dunder
        self.real=real
        self.img=img

    def shownumber(self):
        print(self.real,"i +",self.img,"j")
    # def add(self,num2):
    #     newReal =self.real +num2.real
    #     newimg=self.img+num2.img
    #     return Complex(newReal,newimg)
    def __add__(self,num2):#Dunder
        newReal =self.real +num2.real
        newimg=self.img+num2.img
        return Complex(newReal,newimg)
    def __sub__(self,num2):#Dunder
        newReal =self.real -num2.real
        newimg=self.img-num2.img
        return Complex(newReal,newimg)
num1=Complex(1,3)
num1.shownumber()
num2=Complex(2,5)
#DUNDER FUNCTION -->double underscore:
# num3=num1.add (num2)   
# num3.shownumber()
num3=num1+num2#want this by using dunder function
num3.shownumber()
num4=num3-num1
num4.shownumber()
#LEARN MORE ABOUT PYTHON USING docs.python.org
class circle:
    def __init__(self,radius):
        self.radius=radius
    def Area(self):
        return 3.14*self.radius**2
    def perimeter(self):
        return 2*3.14*self.radius
c1=circle(4)
print("area is:",c1.Area())
print("perimeter is:",c1.perimeter())
#EMPLOYEE --------------------------------------
class employee:
    def __init__(self,role,dep,sal):
        self.role=role
        self.dep=dep
        self.sal=sal
    def showDetails(self):
        print("role is:",self.role)
        print("department is:",self.dep)
        print("salary is:",self.sal)
e1=employee("accountant","finance","80,000")
e1.showDetails()   
class engineer(employee):
    def __init__(self,name,age):
        self.name=name
        self.age =age
        super().__init__("engineer","IT","75,000")
engin1=engineer("samina",24)
engin1.showDetails()
#DUNDER FUNCTION
class order :
    def __init__(self,item,price):
        self.item=item
        self.price=price
    def __gt__(self,o2):
        return self.price>o2.price

o1=order("chips",20)
o2=order("pepse",50)  
print(o1>o2)      
