#nested dictionary
#we can make a value itself a dictionary
students={
    "name" : "rahul",
    "subjects" : {
        "phy" : 97,
        "maths" : 99,
            "english" :90    }
}
print(students["subjects"]["maths"])