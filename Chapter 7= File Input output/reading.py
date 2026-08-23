f = open("demo.txt","r")
data = f.read() #read entire file
# data = f.read(5) #read first 5 word
line1 = f.readline() #read one line at a time
print(data)
print(line1)
# print(type(data))
f.close()