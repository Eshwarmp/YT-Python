import time

cities = {
    "A":"Shivamogga",
    "B":"Savalanga",
    "C":"Shikaripura",
    "D":"Shiralakoppa"
}
routes = {
    ("A","B"):(23,7),
    ("A","C"):(51,15),
    ("A","D"):(70,20),
    ("B","A"):(23,7),
    ("B","C"):(27,13),
    ("B","D"):(47,13),
    ("C","A"):(51,15),
    ("C","B"):(27,13),
    ("C","D"):(18,7),
    ("D","A"):(70,20),
    ("D","B"):(47,13),
    ("D","C"):(18,7),
}

while True:
    print("         \"Welcome To K.S.R.T.C\"            ")
    for k,v in cities.items():
        print(f"{k} = {v}")
    print("Choose the source and destination of your jouney: \n")
    source = input("Starting point of your journey: ").upper()
    destination = input("Destination of your journey: ").upper()
    n = int(input("Number of passengers: "))
    if(source,destination)in routes:
        dist,charge = routes[source,destination]    
        cost = n*(dist+charge)
        print(f"Journey from {cities[source]} to {cities[destination]}.")
        print(f"Total fare amount is Rs.{cost}")
        print("         \"Happy Journey\"")
        print("         \"Visit again\"")
    else:
        print("Route is not available")
    time.sleep(5)        