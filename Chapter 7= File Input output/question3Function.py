def check_for_word():
    with open("practice1.txt","r") as f:
        data = f.read()
        word = "learning"
        if (data.find(word)!= -1):
            print("found")
        else:
            print("not found")
check_for_word()