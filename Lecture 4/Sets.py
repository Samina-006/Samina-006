#Sets 
# collection of unorder items each element in set must be unique and immutable no repitition
#set is mutable but elements are immutable
#tuble ,float,boolean ,int str can be store in set but list and dict can't bcz they are mutable
collection={1,0,2,2,3}#duplicate values will get ignored while printing and will get in order
print(collection)
print(type(collection))
print(len(collection))#num of items ignoring duplicatings
#EMPTY SET
collect={}#syntax of empty dict
collection=set()
#METHODS
#Add
collection.add(44)
collection.add(1)
collection.add(5)
collection.add(5)
collection.add((1,4,5,6))#tuple
collection.add("python")
#unhashable type mutable
print("After add",collection)
#remove
collection.remove(1)
print("remove",collection)#if remove element not existing error will come
#clear
set={11,22,33}
print(len(set))
set.clear()
print("clear",set)
#pop clear ram=ndom value
new={"coding","python","apna college","me"}
print(new.pop())
#IMPORTANT UNION combine both set values and return new unique set
set1={1,2,3,4,5}
set2={0,1,2,5,6,4}
print("union",set1.union(set2))
#intersection
print("intersection",set1.intersection(set2))


