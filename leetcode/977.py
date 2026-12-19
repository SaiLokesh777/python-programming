# nums = [-4,-1,0,3,10]
# squared = [x**2 for x in nums]
# squared.sort()
# print(squared)

# class Solution(object):
#     def sortedSquares(self, nums):
#         squared = [x**2 for x in nums]
#         squared.sort()
#         return squared

nums = [-4,-1,0,3,10]
for i in range(len(nums)):
    nums[i] = nums[i]**2
nums.sort()
print(nums)
