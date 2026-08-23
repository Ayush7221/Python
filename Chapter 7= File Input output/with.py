with open("sample.txt","r") as f: #it automaticaly close the file
    data = f.read()
    print(data)


with open("sample.txt","w") as f: 
    f.write("new data")