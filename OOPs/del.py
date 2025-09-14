#del keyword: DELETE objects or even properties of objects
class Student:
    def __init__(self,name):
        self.name=name
s1=Student("amna")
print(s1.name)
del(s1)
#print(s1.name) #->error
#PRIVATE ATTRIBUTES :sensitive att or method dont have any access outside class,PUBLIC ATTRIBUTES
class Account:
    def __init__(self, acc_password,acc_no):
        self.acc_password=acc_password
        self.__acc_no=acc_no#put 2 underscores before accno so private
    def reset_pass(self):
            print(self.__acc_no)
acc1=Account("abc123","1211")
#print(acc1.__acc_no) can't access __acc_no bcz private 
acc1.reset_pass()
#in python we implement private public conceptually unlike c++
class Person:
     __name="sam"
     def __hello(self):#private cant access can be used in fun inside class
          print("hy")
     def welcome(self):
          self.__hello()
          
p1=Person()
p1.welcome()
#print(p1.__name)#cant access




