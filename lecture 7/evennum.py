#print even num
with open("even.txt","w") as w:
    w.write("1,2,22,4,3,5,7")

#carryout individual num ,parse/caste,check
#Split method to convert to list str to list
with open("even.txt","r") as r:
 data=r.read()
 num=""
 for i in range(len(data)):
    if (data[i]=="," ):
       num=int(num)
       if(num%2==0):
          print(num)
       num=""#reset
    else:
       num +=data[i]
if num!="":
   num=int(num)
   if(num%2==0):
    print(int(num))#last digit

        #ORRRRRRRRRRRR
print("ORRRRRRRRRRRRRRRRR")
with open("even.txt","r") as rr:
   count=0
   data=rr.read()
   print(data)
   numss=data.split(",")
   val="" 
   for val in numss:
      if(int(val)%2==0):
         count+=1
print("even numbers in even.txt file are:",count)

    