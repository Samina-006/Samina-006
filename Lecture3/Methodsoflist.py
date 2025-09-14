#METHOODS OF LIST
#APPEND =adds element at end of list
list=[1,2,1,3]
list.append(4)
print(list.append(5))#append return none
print(list)#2,1,3,4 (mutating list)
#SORT (sort in ascending order )
list.sort()#return none value if printed list.sort()
print("Ascending",list)#(auto sort in ascending)
#DESCENDING
list.sort(reverse=True)
print("Descending",list)
Fruits=["Apple" ,"Banana","leechy"]
Fruits.sort()
print("Sorting in string",Fruits)
Fruits.sort(reverse=True)
print("Reverse string:",Fruits)
#INSERT
#Fruits.index("Apple","AA")
#print(Fruits) =inserting can't be applied in strings
list.insert(3,33)
print(list)
#REMOVE(remove first occurence of an element)
#POP(delete element at index)
list.pop(2)
print(list)
list.remove(1)
print("After removal",list)






