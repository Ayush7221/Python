#figure out a way to store 9 & 9.0 as seperate value in the set
set1 = {9,"9.0"} #1 option
set2 = {
    ("float",9.0),
    ("int",9)
}
print(set1)
print(set2)