arr = [1,2,34,3,4,5,7,23,12]
count=0
for i in arr:
    if i%2 != 0:
        count+=1
if count >=3:
    print("true")
else:
    print("false")