import time
timestamp = time.strftime('%H:%M:%S')
print(timestamp)
print(type(timestamp)) # Returns String
if ("06:00:00" <= timestamp<"12:00:00") :
    print("Good Morning")
elif("12:00:00"<=timestamp<"16:00:00"):
    print("Good Afternoon")
elif(timestamp>"21:59:59"):
    print("Good Night")
else:
    print("Keep Working.")         