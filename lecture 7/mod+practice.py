#MODULES: a code library :os module
#first we import it in code some modules are pre installed in python
#to install external module we write pip/pip3 install tensorflow(ml module)
#os module is pre installed
#import os
#os.remove("lecture 7\\demo.txt")
#PRACTICE
with open("practice.txt","w")as f:
    f.write("Hi everyone\nwe are learning python\ni am loving learning it\ni am writing code in python \ni like programming in python")
#replace python occurences
with open("practice.txt","r")as f:
    data=f.read()
    new_data=data.replace("python","java")
    print(new_data)
with open("practice.txt","w")as f:
    f.write(new_data)
# with open("practice.txt", "r") as f:
#     final_data = f.read()
#     print("\nFinal file content:")
#     print(final_data)
#SEARCHINg
def check_for_word():
 with open("practice.txt","r")as f:
    search=f.read()
    if(search.find("larning")!=-1):
        print("word found....")
    else:
        print("not found...")
check_for_word()
#FIND
def check_for_line():
   word="left"
   data=True
   line_no=1
   with open("practice.txt","r") as f:
      while data:
         data=f.readline()
         if(word in data):
            print(line_no)
            break
         line_no += 1
   return-1
print(check_for_line())
