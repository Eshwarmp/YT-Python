a = [2,1,3,4,3,2,2]
ab = list(set(a))
if (len(ab)<2):
    print(-1)
else:
    ab.sort()
    print(ab[-2])    