#Print numbers 1 to n, but for multiples of 3 print "Fizz", for 5 print "Buzz", for
#both print "FizzBuzz"
n = 100
for i in range (1,n+1):
    if(i%3==0 and i%5==0):
        print("FizzBuzz")
    elif(i%3==0):
        print("Fizz")
    elif(i%5==0):
        print("Buzz")
    if(i%3!=0 and i%5!=0):
        print(i) 
        