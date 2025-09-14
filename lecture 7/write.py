#write
f = open("lecture 7\\demo.txt","w")
f.write("i want to learn machine learning")#overwrite
f.close()
#NOW TO APPEND
f = open("lecture 7\\demo.txt","a")
f.write("\nI also want to learn javascript")
f.close()
#if we open file in "a " and "w" mode and it doesnt exist if we run it will be created
#r+ mai truncate nai hoti overwrire h jati hain
#w+ mai truncate h jati
f = open("lecture 7\\demo.txt","r+")
f.write("sam")
print(f.read())#read from point where pointer has left writing
f.close()#overwrite sam in start 
#-----------------------------------------
f = open("lecture 7\\demo.txt","w+")
print(f.read())#all truncated
f.write("samina shahid")
f.close()
#in append+ also if u read blank space will conme as pointer is at end of line
f = open("lecture 7\\demo.txt","a+")
print(f.read())#at end cursor
f.write("\nAge=19")
f.close()
# WITH key word
with open("lecture 7\\demo.txt","r") as f:
    data=f.read() # alias=f
    print(data)
    #with with syntax it is not necessary to close file explicitly
    


