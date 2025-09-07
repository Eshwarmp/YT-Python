# Enumerate is a built-in function in Python which will allow you to loop over a 
# sequence and allow you to get the index and value of each element at the same time.

fruits = ['Apple','Banana','Mango']
for index,fruit in enumerate(fruits):
    print(index,fruit)
print("\n")    
    
# And also we can change the starting index of the array like,,

# for index,fruit in enumerate(fruits,start=1):
    # print(f"{index}:{fruit}")    
print(list(enumerate(fruits)))    