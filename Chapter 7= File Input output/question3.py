#search if the word "learning " exists in the file or not
with open("practice1.txt","r") as f:
    data = f.read()
    word = "learning"
    if (data.find(word)!= -1):
        print("found")
    else:
        print("not found")