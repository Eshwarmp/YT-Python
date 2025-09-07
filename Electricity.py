watt = int(input("Enter the number of watts consumed: "))
if(watt<0):
    print("Enter the watts in positve number.")
elif(100>=watt>0):
    amount = watt*5
    print(f"Final bill to be payed is \u20B9{amount}")
elif(200>=watt>100):
    cash = (watt - 100)*7
    total = 500+cash
    print(f"Final bill is \u20B9{total}")
else:
    pay = (watt - 200)*10 
    final = 500+700+pay
    print(f"Final bill is \u20B9{final}")   
# We can print Rupees symbol by using the code \u20B9 
# By making use of f-strings we can make the program more readable.    