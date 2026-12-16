l = [1, 2, 3, 3, 4, 4, 5, 6]
a = set(l)

for i in a:
    count = 0
    for j in l:
        if i == j:
            count += 1
    print(f"no of repeated {i} number is", count)


"""list comprehension"""
repeated_numbers = [i for i in a if [j for j in l if j == i].count(i) > 1]
print("Repeated numbers:", repeated_numbers)