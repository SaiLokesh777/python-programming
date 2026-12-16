class Solution(object):
    def sum(self, num1, num2):
        sum=0
        sum=num1+num2
        return sum
sol=Solution()
num1=int(input("enter first number: "))
num2=int(input("enter second number: "))
print(sol.sum(num1, num2))