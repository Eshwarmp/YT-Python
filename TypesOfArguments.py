# def avg(a=4,b=8):
#     average = (a+b)/2
#     print("The average of",a,"and",b,"is",average)
# avg(3,1)    
# avg(2)
# avg(b=6)
# avg() 

# def name (fname,mname="M",lname="P"):
#     print("Hello,",fname,mname,lname)
# name("Eshwar")    
# name("Eshwar",mname="Matadh")
# Until here, above are the examples for default arguments.


# Variable Length arguments
# def average(*numbers): # Here we do not need to declare the number of arguments.
#     print(type(numbers)) # It is taking the numbers in the form of tuple.
#     sum = 0
#     for i in numbers:
#         sum=sum+i
#     print("The average of given numbers is",sum/len(numbers))
#     print(numbers[3]) # We can access any of the element of the tuple using index

# average(3,2,2,3)  

def name(**num):
    print(type(num)) # This returns the dictionary type
    print(num)
name(Name="Eshwar",age=20, Nationality="Indian")    
    
    
