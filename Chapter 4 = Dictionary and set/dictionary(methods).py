student = {
    "name":"Ayush",
    "marks":{
        "phy":98,
        "chem":99,
        "math":100,
    }
}
print(student.keys()) #returns all keys (not in nested one)
print(list(student.keys())) # to make list of keys
print(len(student))
print(student.values()) #returns all values(count nested key and values as values)
print(student.items()) #returns all(key,values) pairs as tuples
pairs=list(student.items())
print(pairs[0])

print(student.get("name"))# returns the values according to key 

student.update({"city":"Kathmandu"}) #insert the specific items to the dictionary
print(student)  