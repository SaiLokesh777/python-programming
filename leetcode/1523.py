s= int(input("Enter starting number: "))
e= int(input("Enter ending number: "))

count=0
for i in range(s,e+1):
    if i%2 != 0:
        count+=1
print("Explanation: The odd numbers between s and e are", count)