# List Methods: The methods which help us to modify the list.
# Append, Sort, Reverse, Count, Copy, Index, Insert, Extend

l = [12,5,4,21,12,44]
print(l)
print("The length of the given list is",len(l))
l.remove(5) #Removes particular element from the list.
print("After removing an element from the list",l)
# Append function help us to add the elements to the last.
l.append(45)
print("After Append:",l)
l.sort()
print("Ascending:",l) #Sorts the list in ascending order.
l.sort(reverse=True)
print("Descending:",l) #Sorts the list in descending order.
l.reverse()
print("Reverse:",l) #It reverses the list i.e, last element to first and first to last
print("The number of times 12 repeated in the list is",l.count(12))
# Count function returns the number of times the element is getting repeated in list.

# m = l # Here m is just like a reference of l, so if we modify the contents of m list
# m[0] = 0 # also, the contents of l also gets modified.
# print(l) 

a = l.copy()
a[1]=11 # Here the thing is different as we use copy function, if we modify 'a' list
print("After making use of the copy function:",l) # then it doesn't effects the 'l' list. 

# Index function help us to know the index of the given element in the list
print("The index of 21 is",l.index(21))

# Insert function help us to insert the element at particular index in the list
l.insert(4,"Insert")
print("After insert fucntion:",l)

#Extend function: Help us to extend the given list by adding new list at end, but it
# modifies the given list.
l.extend([32,23]) 
b = [29,92]
l.extend(b)
print("After extending the list:",l)

# Both the extend and concatenate are similar but the thing is extend modifies the 
# given list whereas the concatenate creates the new list by adding the two lists

c = l+b
print("After concatenation:",c)