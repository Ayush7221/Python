#Expression execuation lusing tuple unpacking


# 1.string and numeric values can operate together with *
a,b=2,3
txt="@"
print(2*txt*3)


# 2.string and string values can operate together with +
a,b="2",3
txt="@"
print((a+txt)*b)


# 3.numeric values can operate with all arthmetic operators
a,b=2,3
c=4
print(a+b*c)


# 4.arthemetic operators with integer and float will result in float
a,b=3,4.5
c=a*b
print(c)



# 5.result of division operator with two integers will be float
a,b=1,3
c=a/b
print(c)

# 6.integer division with float and int will give int displayed as float
a,b=4.5,2
c=a//b
print(c,a/b)


"""this is 
   a multi line 
   comment """