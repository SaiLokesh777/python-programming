num=[5,2,6,8,1,0]

for i in range(len(num)):
    min_index=i

    for j in range(i+1,len(num)):
        if num[j] < num[min_index]:
            min_index=j
    temp=num[i]
    num[i]=num[min_index]
    num[min_index]=temp

print(num)

