n=10
l=[]
while n>0:
   binary=n%2 
   l.append(binary)
   n=n//2
rev=list(reversed(l))
for i in rev:
    print(i,end="")