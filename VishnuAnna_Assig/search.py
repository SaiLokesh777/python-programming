lis=[]
count=0
for i in range(1,11):
    n=int(input(f"Enter {i} student marks: "))
    lis.append(n)
    if n==50:
        count+=1
print(f"Number of students who scored 50 marks: {count}")