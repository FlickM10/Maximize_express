from typing import List

nums = [1, -5, 4, 3, 1/7, 9, -7]

if len(nums) < 3:
	print("0")
nums.sort()
n = len(nums)
a = nums[n - 1]
b = nums[n - 2]
c = nums[0]
print(a + b - c)
