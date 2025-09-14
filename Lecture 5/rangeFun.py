#RANGE func
#return sequence start from 0 by default and increase by 1 by default
#not a data type
#step size by default =1 and ending at 5 in range (5)
seq=range(5)
print(seq[0])
print(seq[1])
for i in seq:
    print(seq[i]) #OR PRINT(i)
#or
print("****************************")
for a in range(10):
    print(a)
#ways to write range function
#range(start?,stop,step size?) stop cumpolsory
print("******************************")
for a in range(2,21,4):#start stop stepsize
    print(a)
#print number from 100 to 1
for ac in range(100,0,-1):
    print(ac)
#print multi table of n
n=int (input("enter number"))
for nn in range (1,11):
    print(n,"*",nn,"=",n*nn)


      