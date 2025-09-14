#Dictionary
# store Key:val pairs
#word act as key :meaning as value
#they are unordered,mutable and dont allow duplicate keys
info={
    "key" : "value",
    "name": "samina",
    "age" : 35,
    "is_Adult" : True,
    "marks" : 90,
    "subjects" :["C++","python"],#list
    12.99 :99.44#key can be float
    #keys are only strings and int or float or can be tuple however values can be list tuple anyrhing that is mutable or immutable


}
#dic have no index
print(info)
print(info["name"])
print(info["subjects"])
#overwrite
info["name"]="Amna"
#NEW key-val
info["surname"]="shahid" 
print(info)
#we can make empty dict
null_dict="" #can add val in it later


