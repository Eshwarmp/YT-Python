# Converting the roman number into integer.
a = input("Enter roman number:").upper()
values = {
    'I':1,
    'V':5,
    'X':10,
    'L':50,
    'C':100,
    'D':500,
    'M':1000
}
total = 0
for i in range(len(a)):
    if i+1<len(a) and values[a[i]]<values[a[i+1]]:
        total-=values[a[i]]
    else:
        total+=values[a[i]]   
print(total)         