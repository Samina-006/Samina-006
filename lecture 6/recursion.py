#RECURSION
#function call itself repetedly 
def show(n):
    if(n==0):#Base case
        return
    else:
        print(n)
        show(n-1)
    print("END")
    
show(5)#5 4 3 2 1
#call stack :6 layers will be in stack as function called 6 times ,,top layer where condition become false for n=0 will be destroyed
#END will be printed when call stack is ending 
#as call stack end function end
#if i remove base case it woll run infinitely crash
def factorial (n):
    if (n==0 or n==1):
        return 1
    elif(n<=0):
         return
    else:
        return n*factorial(n-1)
    
f=factorial (4)
print(f)
print("*********************sum of n nums*********************")
def sumOfnums(n):
    if(n==0 or n==1):
        return 1
    else:
        return n+sumOfnums(n-1)

s=sumOfnums(4)
print(s)
print("*********************list******************")
nums=[1,2,3,4,5,6,7,8]

def printList(list ,idx=0):
        if(idx==len(list)):
            return
        print(list[idx] , end=" ")
        printList(list ,idx+1 )

printList(nums)