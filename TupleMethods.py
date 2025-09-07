# Since Tuples are immutable we can't directly able to modify them, so for this first
# we need to convert Tuple into List, make any changes and again convert List into
# Tuple.
# Note: For Concatenation we don't need to convert into List as we are creating the
# new tuple.
# Methods: Count, Index, Len

# We can apply the list methods to tuple if we convert the tuple into list

tup = (2,1,4,21,5,43)
print("Initial Tuple",tup)
temp = list(tup) # Converting Tuple into List
print("Printing Tuple as List",temp) 
temp.append("Append") # Appending
temp.remove(43) # Removing
temp[0]=0 # Modifing
print("Temporary List after making modification",temp) 
tup=tuple(temp) # Converting List into Tuple back again
print("Modified Tuple:",tup) # Print Modified Tuple

# Tuple Methods: 

put = ("Start", 1,2,3,2,1,1,3,5,4,"End")
print("The given Tuple is",put)
print("The length of the given Tuple is",len(put))
print("The index of the first occurance of the given element is",put.index(1))
# We can give the range from which we need to search the element and find its index,
print("The index of the number 1 in the range of index 2-7 is",put.index(1,2,7))
# If we try to find the index of the number which is not present in the Tuple, then it
# will produce the "Value Type Error".