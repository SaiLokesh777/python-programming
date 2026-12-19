n = [4,1,2,1,2]
nums=set(n)
for i in nums:
    count=0
    for j in n:
        if i==j:
            count+=1
    if count==1:
        print(i)
