x=23
sum=0
for ch in str(x):
    sum += int(ch)
if x%sum==0:
    print(sum)
else:
    print("-1")


