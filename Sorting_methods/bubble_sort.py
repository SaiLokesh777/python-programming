num=[2,5,6,1,97,34,87,12,0]

for i in range(len(num)):
    for j in range(0,len(num)-i-1):
        if num[j]>num[j+1]:
            temp=num[j]
            num[j]=num[j+1]
            num[j+1]=temp
print("Ascending order:", num)      
print("Descending order:", num[::-1])      
        
