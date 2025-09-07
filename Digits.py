n = 20
digits = [int(d) for d in str(n)]
# print(digits)
count = 0
for i in range(len(digits)):
    if(digits[i]==0):
        continue
    elif(n%digits[i]==0):
        count+=1
print(count)     

  
