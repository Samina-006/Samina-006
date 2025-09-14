#Function :Block of statements
#def: function define
def calcsum(a,b):
    s=a+b
    #or return a+b
    return s
print("sum is:",calcsum(2,3))# function call ,(2,3)arguments
#functions are used to remove redudancy from code
def print_hello():
    print("hello")
print_hello()
p=print_hello()
print(p)#return none as this fun is not returning anything
#functions can be with parameter or without parameter may or maynot return
def avg(a,b,c):
    if(a==0):
        sum=b+c
    else:
        sum=a+b+c
    avge=sum/3
    return avge
a=avg(12,12,12)
print(a)