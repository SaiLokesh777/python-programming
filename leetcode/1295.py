nums = [12,345,2,6,7896]
count=0
for ch in nums:
    if len(str(ch))%2==0:
        count+=1
print(count)