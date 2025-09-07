# Update, Clear, Pop, PopItem, Del
emp = {1: 59,2:87,3:57,4:80}
emp1 = {99:38,98:88}
print("\nEmp =",emp)
print("\nEmp1 =",emp1)
emp.update(emp1)
print("\nUpdating emp1 values with emp",emp)
emp1.clear() # Clears all the elements of the dictionary
print("\nAfter clearing the elements of emp1",emp1)
emp.pop(3) # Removes the given key-value pair
print("\nPop method",emp)
emp.popitem() # Removes the last item of the dictionary
print("\nPop-item method",emp)
del(emp1)
# print(emp1)  # This will give rise to an error as there is no emp1 dictionary.
del(emp[2])
print("\nAfter deleting",emp)

