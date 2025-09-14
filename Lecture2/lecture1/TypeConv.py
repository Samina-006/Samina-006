#type conversion
a=1
b=2.23
sum=a+b
c="2"
d="4"
sum1=c+d
#float is superior than int
print(sum)
print(sum1)#24
#string cant be concatineted to int for this we use type cast
e=int("3")
sum2=e+a
print("sum of string plus int is:",sum2)
print(type(e))#int

