""" Running Sum of 1d Array"""

# sum=0
# i= [2, 4, 6, 7, 3, 1]
# j=0
# while j<len(i):
#     sum+=i[j]
#     print(sum)
#     j+=1

i = [2, 4, 6, 7, 3, 1]

total = 0
result = []

for j in range(len(i)):
    total += i[j]
    result.append(total)

print(result)