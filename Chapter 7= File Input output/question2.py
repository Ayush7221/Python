#WAP that replace all occurrences of "java" with "python" in question 1 file
with open("practice1.txt","r") as f:
    data = f.read()

new_data = data.replace("Java","Python")
print(new_data)

with open("practice1.txt","w") as f:
    f.write(new_data)