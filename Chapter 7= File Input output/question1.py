# create a new file "pratice.txt" using python. add the folloeing data in it.
# f = open("practice.txt","w")
# f.write( """
#         Hi everyone 
#         we are learning File I/O
#         using Java.
#         I like programming in java.   
#         """ )

with open("practice1.txt","w") as f:
    f.write("Hi everyone \nwe are learning File I/O\n")
    f.write("using Java.\nI like programmimg in Java.\n")