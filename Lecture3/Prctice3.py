#1-input 3 fav movie and store  them in list
m1=(input("enter first movie name:"))
m2=input("enter second movie name:")
m3=input("enter third movie name:")
mlist=[m1,m2,m3]
print(mlist)
#method2
m=[]
m.append(m1)
m.append(m2)
print(m)
#2-Check if list contains a palindrome
copylist=mlist.copy()
copylist.reverse()
if(copylist==mlist):
    print("A palindrome")
else:
    print("not a palindrome")
#3-count students with grade A in a tuple
tup=('A','C','A','B','A')
print("num of students scoring grade A",tup.count('A'))
#4-Create tuple in form of a list and sort
listTup=['A','C','A','B','A']
listTup.sort()
print(type(listTup))
print(listTup)
