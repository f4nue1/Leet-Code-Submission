# Last updated: 1/1/2027, 6:10:33 PM
1class Solution:
2    def moveZeroes(self, nums: List[int]) -> None:
3        """
4        Do not return anything, modify nums in-place instead.
5        """
6        slow = 0
7
8        for fast in range(len(nums)):
9            if nums[fast] != 0:
10                nums[slow], nums[fast] = nums[fast], nums[slow]
11                slow += 1
12        