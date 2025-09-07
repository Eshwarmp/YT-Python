bill = int(input("Enter the bill amount:\n"))
if(bill>5000):
    print("20% discount applied.")
    amount = (bill*20)/100
    print("The bill to be payed is Rs.",bill-amount)
elif(5000>bill>1000):
    print("10% discount applied.")
    cash = (bill*10)/100
    print("The bill to be payed is Rs.",bill-cash)
else:
    print("No discount applied.")
    print("The bill to be payed is Rs.",bill)
