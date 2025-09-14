#pass statement
#null statement in loop where no work done
# for i in range(5):
#     #empty

# print("some useful work")# error bcz no work in loop
for i in range(5):
    pass # use as placeholder for future code
if i>5:
    pass
print ("some work will be done in future ") 
#practice
print("**************PRACTICE***************")
n=5
sum=0
i=1
while (i<=n):
    sum=sum+i
    i=i+1
print("sum is:" ,sum)
#practice 2
print("***************FACTORIAL*******************")
fac=1
for el in range(1,n+1):
    fac=fac*el
print("factorial of",n," is:", fac)


