# Union, UnionUpdate, Intersection, IntersectionUpdate, Symmetric difference,
# difference, isdisjoint, issuperset, issubset, add, update, remove, discard, pop, del
# clear
s1={2,4,5,6}
s2={1,2,4,7,9}
print("A =",s1)
print("B =",s2)
print("Union of two sets =",s1.union(s2)) # Returns the combination of both the sets
# s1.update(s2)
# print(s1)
print("Intersection of two sets =",s1.intersection(s2)) # Returns the common elements of both set.
# s2.intersection_update(s1)
# print(s2)
# Symmetric difference is nothing but union - intersection
print("Symmetric differnce =",s1.symmetric_difference(s2))
print("A - B (only in A) =",s1.difference(s2))
print("B - A (only in B) =",s2.difference(s1))
print("Disjoint =",s1.isdisjoint(s2)) #If there is a common element in both set then
# returns false else true.
print("Is S1 is superset for S2 =",s1.issuperset(s2)) # Returns true only when all the
# elements of s2 are present in s1.
print("Is S1 is subset of S2 =",s1.issubset(s2)) # Returns true only when all the ele
#ments of s1 are present in s2.
s1.add(1)
print("S1 after add method =",s1)
s3 = {"This","!",2}
s2.update(s3)
print("S2 after updating with S3 =",s2)
s1.remove(1)
print("S1 after removing element \"1\" =",s1)
# Note: The main difference between the remove method and discard method is 
# remove method throws an error if we try to remove an element that is not present in
# the set, whereas the discard method doesn't throws an error if we try to remove an 
# element that is not present in the set

# s1.remove(1) # This will throws an error as 1 is not present in the set.
# print(s1)

s1.discard(1)
print("S1 after using discard method to remove the element that is not even present in the" 
      "set =",s1)
item = s2.pop() # Removes the random element from the set.
print("After popping =",s2)
print("Popped element is",item) # Returns the popped element from the set.
s4 = {"delete",10,"del"}
del(s4)
# The main difference between the del and clear method is 
# del method completely deletes the set whereas the clear method removes all the 
# elements of the set instead of deleting the set.
s3.clear()
print(s3) # This returns the empty set that doesn't contain any element.

#Find the sum of elements in the set
a = (1,2,3,4,5)
total = 0
for x in a:
    total=total+x
print("Sum of set elements is",total) 
# The above thing can be done simply through the help of built-in function.
print("The sum of set elements is",sum(a)) 