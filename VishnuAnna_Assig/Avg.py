
def avg(marks):
    total = sum(marks)
    return total / len(marks)

marks = []
for i in range(5): 
    
    mark = int(input(f"Enter marks for subject {i+1}: "))
    marks.append(mark) 

print("Average marks: ", avg(marks))
