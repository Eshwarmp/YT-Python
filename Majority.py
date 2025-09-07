a = [1,1,3,2,1]
for i in a:
    # print("The number of times",i,"repeating in the array is",a.count(i))
    if(a.count(i)>=len(a)//2):
        print(i,"is the majority number")
        break
    else:
        print("No majority number")    