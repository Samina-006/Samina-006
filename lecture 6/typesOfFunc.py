#types of function
print("samina","shahid",end="--")#sep is auto space built in fun
print("sam")#end is used for next line auto "\n".
#built in func
#print(),len(),range(),type()
#user defined
#DEFAULT PARAMETER
def cal_prod(a=1,b=1):
    return a*b
cal_prod()#error without arg if values not def in parameter
def sum(a,b=1):
    return a+b
print(sum(2))#a=2 b default
print("***************practice********************")
#PRACTICE
num=[1,2,3,4,5,6]
def length(list):
    print(len(list))
length(num)
print("********************2*********************")
print("in same line")
print(num[0],end=" ")
print(num[2])
print("*********print whole list**************")
def print_list(list):
    for item in list:
        print(item,end=" ")
print_list(num)
print("***************factorial***************")
def factorial(n):
    fact=1
    for i in range(1,n+1):
        fact *= i
    return fact
print("factorial is :",end=" ")
f=factorial(4)
print(f)
#USD -> PKR
#1dollar =83pkr
def convertTOpkr(USD_val):
    pkr_val=USD_val*83
    print(USD_val,"USD=",pkr_val,"PKR")
convertTOpkr(12)

