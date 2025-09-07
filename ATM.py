import time
current = time.strftime('%H:%M:%S')
amount = int(input("Total amount of bill: "))
people = int(input("Number of people sharing the people: "))
tip = input("Whether to add tip or not: ")
if(tip!=("no" or "No")):
    money=int(input("Enter the percentage of tip you wanna add: "))
    total = amount+(amount*money)/100
    print(f"\nFinal bill is \u20B9{round(total):.2f}")
    per = total/people
    print(f"Each person should pay \u20B9{round(per):.2f}")
    if("8:00:00"<current<"12:00:00"):
        print("Good Morning, have a good day")
    elif("12:00:00"<=current<"16:00:00"):
        print("Good Afternoon, have a good day") 
    else:
        print("Good Evening, have a good day")      

else:
    print(f"\nFinal bill is \u20B9{round(amount):.2f}")  
    single = amount/people
    print(f"Each person should pay \u20B9{round(single):.2f}")
    if("8:00:00"<current<"12:00:00"):
        print("Good Morning, have a good day")
    elif("12:00:00"<=current<"16:00:00"):
        print("Good Afternoon, have a good day") 
    else:
        print("Good Evening, have a good day")
