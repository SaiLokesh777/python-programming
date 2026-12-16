def fizzbuzz(n):
    result = []
    for j in range(1, n + 1):
        if j % 3 == 0 and j % 5 == 0:
            result.append("FizzBuzz")
        elif j % 3 == 0:
            result.append("Fizz")
        elif j % 5 == 0:
            result.append("Buzz")
        else:
            result.append(str(j))
    return result
n=int(input("Enter a number: "))
print(fizzbuzz(n))



# n = 6
# result = []

# for j in range(1, n + 1):
#     if j % 3 == 0 and j % 5 == 0:
#         result.append("FizzBuzz")
#     elif j % 3 == 0:
#         result.append("Fizz")
#     elif j % 5 == 0:
#         result.append("Buzz")
#     else:
#         result.append(str(j))



