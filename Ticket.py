import time
while True:
    print("         \"Welcome To K.S.R.T.C\"            ")
    A = "Shivamogga"
    B = "Savalanga"
    C = "Shikaripura"
    D = "Shiralakoppa"
    print("Choose your source and destination for the journey:")
    print("A = Shivamogga\nB = Savalanga\nC = Shikaripura\nD = Shiralakoppa")
    source = input("Starting Point of the Journey: ").upper()
    destination = input("Destination of the Journey: ").upper()
    n = int(input("Enter the number of passengers: "))
    if (source=="A" and destination=="C"):
        dist = 51
        cost = n*(dist+15)
        print("Journey from ",A,"to",C)
        print("Total fare amount is ",cost)
    if(source=="A" and destination=="B"):
        dist=23
        cost=n*(dist+7)
        print("Journey from",A,"to",B)
        print("Total fare amount is",cost)    
    if(source=="A" and destination=="D"):
        dist=70
        cost=n*(dist+20)
        print("Journey from",A,"to",D)
        print("Total fare amount is",cost)    
    if(source=="D" and destination=="A"):
        dist=70
        cost=n*(dist+20)
        print("Journey from",D,"to",A)
        print("Total fare amount is",cost)    
    if(source=="D" and destination=="C"):
        dist=18
        cost=n*(dist+7)
        print("Journey from",D,"to",C)
        print("Total fare amount is",cost)    
    if(source=="D" and destination=="B"):
        dist=47
        cost=n*(dist+15)
        print("Journey from",D,"to",B)
        print("Total fare amount is",cost)   
    if(source=="B" and destination=="A"):
        dist=23
        cost=n*(dist+7)
        print("Journey from",B,"to",A)
        print("Total fare amount is",cost)
    if(source=="B" and destination=="C"):
        dist=28
        cost=n*(dist+12)
        print("Journey from",B,"to",C)
        print("Total fare amount is",cost)
    if(source=="B" and destination=="D"):
        dist=47
        cost=n*(dist+15)
        print("Journey from",B,"to",D)
        print("Total fare amount is",cost)
    if(source=="C" and destination=="A"):
        dist = 51
        cost = n*(dist+15)
        print("Journey from ",C,"to",A)
        print("Total fare amount is ",cost)        
    if(source=="C" and destination=="B"):
        dist=28
        cost=n*(dist+12)
        print("Journey from",C,"to",B)
        print("Total fare amount is",cost)
    if(source=="C" and destination=="D"):
        dist=18
        cost=n*(dist+7)
        print("Journey from",C,"to",D)
        print("Total fare amount is",cost)
    #("Route is not available...")    
    print("         \"Happy Journey\"           ") 
    print("\n")   
    time.sleep(5.5)



