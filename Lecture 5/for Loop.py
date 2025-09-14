# #for loop
# nums=[1,2,3,4,5]
# veg=["potato","brinjal","bell pepper"]
# tup=(1,2,3,4,5,6,7)
# for val in tup:#if wanna traverese on datatype list etc use for loop
#     print(val)
# else:
#     print("end")
# #else work when loop ends
# str="samina shahid"
# for char in str:
#     if (char=='i'):
#         print("i found")
#         break
#     print(char)#out of if 
# else:
#     print("END")

##PRACTICE
nums=[1,4,9,6,25,49,64]
for val in nums:
    print(val)
#linear search tuple
tup=("samina","Amna","rabia")
for t in tup:
    if(t=="Amna"):
        print("found")
        break
else:
    print("not found")
num=(1,4,9,16,25,36,49,64,81,100,49)
x=49

id=0
for el in num:
    if(el==x):
        print("numver found at idx",id)
    id+=1
   # break

