#if-elif-else(SYNTAX)
#if(condition)
Age=15
if(Age>=18): #next line after tab space
    print("can vote and apply for licence")
    print("can drive")
    #elif e.g else if
elif(Age<=16):
    print("not Applicable")

    light=input("enter color of light:")
if(light=="green"):
    print("go")
elif(light=="yellow"):
    print("get ready")
else:
    print("stop")
#grade
marks=int(input("enter marks:"))
if(marks>=90):
    print("grade A")
elif(marks<90):
    print("grade B")
elif(marks>=70 and marks<80):
    print("grade C")
else:
    print("grade D")


