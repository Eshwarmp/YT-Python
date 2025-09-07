a = [54,5]
for i in range(len(a)):
    for j in range(i+1,len(a)):
        if(a[i]==a[i+1]):
            print("Unique")
            exit()
print("Not unique")       
