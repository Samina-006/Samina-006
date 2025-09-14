#List 
#Built in data type
marks=[23.3,24.4,37,7]
print(marks)
print(type(marks))
print (marks[0])
#strings are immuatable and lists are mutable in python
#in list you can access and index and can change it as well
marks[0]=33
print(marks)
#if i try to access index beyond range it will throw error
#SLICING (list ka tukra)
print("slicing",marks[2:4])
#it does have neg index like strings
print(marks[-3:-1])

