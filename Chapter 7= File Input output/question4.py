# WAP to find in which line of the file does the word "learning" occur first.
# Print -1 if not found.
def check_for_line():
    with open("practice1.txt","r") as f:
        data = True
        word = "Python"
        line_no = 1
        while data :
            data = f.readline()
            if (word in data):
                print(line_no)
            line_no += 1
    
    return -1

check_for_line()