a = 3
b = 4
print (a) if a>b else print("=") if a==b else (b)
# The main theme of the short hand if-else is to avoid the large syntax for small 
# conditions and making the program readable for the small conditions.

# Below line also prints the same as above
c = print("C =",a) if a>b else print("=") if a==b else print("C =",b)