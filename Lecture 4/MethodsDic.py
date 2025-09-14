
students={
    "name" : "rahul",
    "subjects" : {
        "phy" : 97,
        "maths" : 99,
            "english" :90    }
}
print(students["subjects"]["maths"])
#1 return all keys
print(students.keys()) #can be converted to list and tuple
print("typecasted:",len(list(students.keys())))
#total num of keys
print(len(students))
#values return collection of all values
print(students.values())
print("list",(students.values()))
#return key_val pairs as tuples
print(students.items())#can type cast in list
pairs=(list(students.items()))
print(pairs[0])
#returns value to a key
print(students.get("name"))
#things after error dont run thats why we need methods
# update insert new key_val to prev dict
students.update({"city":"rawapindi"})
new_dict={"name" : "samina"}
print(students ,"\n")
students.update(new_dict)
print("UPDATED:",students)
