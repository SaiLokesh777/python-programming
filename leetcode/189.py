l=[1,2,3,4,5,6]
k=3
k=k%len(l)
l=l[-k:]+l[:-k]
print(l)