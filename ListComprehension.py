# List comprehension: Creating List on the flow
lst = [i for i in range(10)]
print(lst) 
# This is nothing but it prints the i value that is there in starting of the square bracket.

# Printing square numbers
squareNumbers = [i*i for i in range(11)]
print(squareNumbers)

#Printing even square numbers
evenSquare = [i*i for i in range(11) if i%2==0]
print(evenSquare)

#Printing odd square numbers
oddSquare = [i*i for i in range(11) if i%2!=0]
print(oddSquare)