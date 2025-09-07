# Sets is a collection of well-defined objects.
# It is an unordered collection of object and it is immutable.
# Sets do not contain duplicate items. We cannot access the elements of the set 
# using their indexes as it is unordered. 
s = {2,4,2,4,5,3,9}
print(s)
ab = {15,"AB",True,32,9}
print(ab)
eshu = {}
print(type(eshu)) # This will give us as Dictionary
ss = set() # This is how we have to create an empty set.
print(type(ss))
for i in ab: # Accessing of set elements using the for loop.
    print(i)