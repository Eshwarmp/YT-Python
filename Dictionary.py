# Dictionary is a combination of key-value pairs seperated by commas and 
# enclosed by curly brackets. It is ordered collection of elements.
# We can access any element easily with its index. Helpful for mapping.

dic = {"name":"Eshwar","age":20,"Eligible":True}
print(dic)
print(dic['name']) # Returns the corresponding value to the given key
print(dic.get('name')) # This also returns the corresponding value to the given key

# The main difference between the above two is the 6th line throws an error if the 
# key that is given is not present in the dictionary whereas the 7th line doesn't 
# throws an error even though the key that is given is not present in the dictionary
# instead it returns as "None".

print(dic.keys()) # Returns all the keys of the given dictionary
print(dic.values()) # Returns all the values corresponding to their keys in the dictionary
print(dic.items()) # Returns all key-value pairs in the dictionary.
for key in dic.keys():
    print(key)
print('\n')
for value in dic.values():
    print(value)
print('\n')
for key,value in dic.items():
    print("The value corresponding to",key,"is",value)    
