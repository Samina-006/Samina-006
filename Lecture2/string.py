#index
str="Samina Shahid"
print(str[4])#we cant change char of a string using index
#slicing for ML
#Breaking strings in pieces
print(str[0:4])#last will not reurn "sami"
print(str[7:len(str)])#shahid
#when we miss last index compiler understand we want to move to end
print(str[0:])
#Negative index(not in c++)
#Backward couting last index=-1
#Apple (-5 -4 -3 -2 -1)
str1="Apple"
print(str1[-5:-1])#Appl
print(str1[-5:])#Apple

#String function
# 1-str.endswith("er.") return true if string ends with this substr
str2="I am studying python"
print(str2.endswith("hon"))#true
#2-Capitalize the first character of string
str4="i am a girl"
print(str4.capitalize())#i capitalize
print(str4)#return with small i
str4=str4.capitalize()
print(str4)#i capital
#3-Replace
str4=print(str4.replace("a","i"))#print return none none stored in str4
str4="Print returns none"
print(str2.replace("python","C++"))#this doesnt make change in  original str2
#4-find return start index of occurenxce
print(str2.find("p"))#14
print (str2.find("python"))
print(str4.find("none"))
print(str4)
#count occurences of a word or car in string 
print(str4.count("r"))#3 times



