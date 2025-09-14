#input output from file
#we store in file bcz ram is volatile
f = open("lecture 7\\demo.txt","r")
data=f.read()
print(data)
print(type(data))
f.close()
#"r" default option reading, "t" by default text files get opened
#r+ means read and write w+= write and read 
#reading particular set of char
f = open("lecture 7\\demo.txt","r")
data=f.read(5)
print(data)
f.close()
#line BY LINE
f = open("lecture 7\\demo.txt","r")
line1=f.readline()
line2=f.readline()
print(line1)
print(line2)
f.close()


