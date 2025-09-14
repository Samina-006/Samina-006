#@static method decorator aik baar banta laikin problem ya ha ka it cant modify class state
class Person:
    name="anonymous"
    # def change_name(self,name):
    #     #self.name=name
    #     #solution
    #     # Person.name=name
    #     # or
    #     # self.__class__.name="rahull"
    @classmethod
    def changeName(cls,name):
        cls.name=name

p1=Person()
p1.changeName("samm")
print(p1.name)
print(Person.name)#->anonymous comes means at change name new space for name created  class name diff obj name diff
#CLASS METHOD:first argument instead self is class 
# 1:staticmethod
# 2:classmethods (cls)
# 3:instance(normal)methods :use self as argument
#PROPERTY DECORATOr
class student:
    def __init__(self,phy,chem,math):
        self.phy=phy
        self.chem=chem
        self.math=math
        # self.percentage=str((self.phy+self.chem+self.math)/3)+"%"#att value depending on calc perc function so make fun as property
    # def calc_perc(self):
    #     self.perscentage=str((self.phy+self.chem+self.math)/3)+"%"
    @property
    def percentage(self):
        return str((self.phy + self.chem + self.math)/3)+"%"

stu1=student(98,99,100)
print(stu1.percentage)
#suppose if recheck and phy score =86 
stu1.phy=86
# stu1.calc_perc()#its fine as well but we can use property decorator
# print(stu1.phy)#but percentage remains same so we use @property
print(stu1.percentage)

#@getter ,@setter explore more
