#TypeCasting : The conversion of one datatype into another datatype.
#Two types : 1. Explicit 2. Implicit
#Explicit: Done intentionally by the developer.
#Implicit: Done by the Python interpreter itself.

a = 5
b = 2.4
print(a+b) #This is an example for the implicit conversion done by the Python interpreter
print(type(a+b))
c = "3"
d = "1.3"
print(int(c)+float(d))
print(type(int(c)+float(d))) #By using int(), float(), str() etc.. like function we can
# convert one type of data into another type of data