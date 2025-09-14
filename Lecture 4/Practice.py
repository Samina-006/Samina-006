#PRACTICE
dict={
    "cat" :"a small animal",
    "table" : ["a piece of furniture","list of facts and figures"]
}

print(dict)
#2
classroom={"Python","java","C++","Python","js","java","Python","java","C++","C"}
print("2:",len(classroom))
#3
c=int(input("Enter marks of chem: "))
Marks={}
Marks.update({"chemistry":c})
b=int(input("Enter marks of bio: "))
Marks.update({"bio":b})
p=int(input("Enter marks of physics:"))
Marks.update({"Phy":p})                        
print("3",Marks)
#3
random={9,9.0}#will print only 9 to make it diff
random={9,"9.0"}#or
random= {
     ("float",9.0), #tuples bcz dict is immutable and cant be stored in set
    ("int",9)
}
print("3-",random)