a = [1,2,3,4,5,6]
sum = 20
count = 0
for i in range(len(a)):
    for j in range(i+1,len(a)):
        if(a[i]+a[j]==sum):
            count+=1
if(count>0):
    print("True")
else:
    print("False")             