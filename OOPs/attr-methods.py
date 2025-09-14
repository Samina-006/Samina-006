#class and instance attributes
#class=owned by whole class , instance:created for specific obj
#s1 ,s2 ,s3 has diff names so we can say its instance attribute aisa data jo har obj ka alag usko self.marks aisa likhain gay
#all students has same data base or all cars from same showroom so its class attribute
class Student:
    college_name="ABC college"#thing which is common among all make it class attribute it will occupy single space
    name="anonymous"#class att / Default 
    def __init__(self,name,marks):
        self.name=name #same name att obj att>class att(presedence)
        self.marks=marks
       
    def welcome(self):
        print("welcome student",self.name)
    def get_marks(self):
        return self.marks

s1 = Student("samina",99)
s1.welcome()
print("you have gotten ",s1.get_marks(),"marks.")
# print(s1.name," ",s1.marks)
# print(Student.college_name)
#Methods:
#class has 2 things attributes and methods
print("*********************2*********************")
class Student_class:
    #or def__init__(self,name,marks) ,, sc1=student class(tony,[99,98,97])
    def __init__(self,marks1,marks2,marks3,name):
        self.marks1=marks1
        self.marks2=marks2
        self.marks3=marks3
        self.name=name
    @staticmethod #a decorator that takes whole function changes it behaviour to static and return it
    def hello():
        print("hello")

    def average(self): #OR --average =sum=0 then for val in marks:
                        #sum+=val
                     #print(sc1.name,"your average score is",sum/3)
        sum=self.marks1+self.marks2+self.marks3
        average=sum/3
        return average
sc1=Student_class(99,99,99,"amna")
sc1.hello()
print("average is:",sc1.average())
#static method in hello method we dont need self so when we run it give error so we make it static and make it at class level 

    
