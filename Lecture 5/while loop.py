#loops are used for repitition
#two types : for and while 
#while a reserved keyword no other variable name can be 
# i =1
# while i<=5:
#     print(i)
#     i+=1
    
# print(i+1)

# count=2
# while count<=20:
#     print("samina")
#     count+=1
#PRACTICE 
#table
# c=1
# n=int (input("enter number"))
# while(c<=10):
#     print(n, "*", c, "=", n*c)
#     c=c+1
# nums=[1,4,9,16,25,36,49,64,81,100] #list
# # c=1
# # while c<=10:
# #     print(c*c)
# #     c+=1
# idx=0
# while idx <=len(nums):
#     print(nums[idx])
#     idx+=1

# nums=(1,4,9,16,25,36,49,64,81,100)#tuple subscriptable
# x=49
# i=0#initialization
# while i < len(nums):
#       if(nums[i]==x):
#           print("found at index",i)
#           break
#       else:
#            print("finding...")
#       i+=1
#BREAK AND CONTINUE
i=0
while i<=10:
        if(i%2==0): #odd print
                i+=1
                continue #skip
        print(i)
        i+=1