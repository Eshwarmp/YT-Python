tup = (1,2,3,4,5)
count = 0
for i in range(len(tup)):
    for j in range(i+1,len(tup)):
        if(tup[i]==tup[j]):
            count+=1
if(count>0):
            print("False")    
else:
            print("True")    