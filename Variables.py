#Variables and Datatypes

'''Variables:- These are like containers which help us to store
the values. It's nothing but creating a placholders in the memory
to store the values.

Datatypes:- It specifies the type of the value that a variable stores
Ex:- a = 5
Here  a is a variable which stores the value 5 in it and it's 
type is 'int'. '''
#Everything that we do in Python is an Object...

a = 8
print(a)
print(type(a)) # int
b = 8.2
print(b)
print(type(b)) # float
c = "av"
print(c)
print(type(c)) # string
d = True
print(d)
print(type(d)) # bool
e = None
print(e)
print(type(e)) # none-type
Li = [2,2.3,["as","df"],{"age":20}]
print(Li)
print(type(Li)) # List is an ordered collection of elements of the
print(Li[2])    # same or different kind. This is mutable.
Li[2] = 32
print(Li)
print(Li[2])
tu = (1,1,3,3.2)
print(tu)      # Tuple is an ordered collection of elements of the 
print(type(tu))# same or different kind. This is immutable
print(tu[1])
# tu[1] = "ad"
# print(tu[1])
Di = {"Name": "Abhi", "Age":20, "College":"NMIT"}
print(Di) # Dictionary is the unordered collection of elements with
print(type(Di)) # key-value pairs. 