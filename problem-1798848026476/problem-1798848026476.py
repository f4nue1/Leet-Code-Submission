# Last updated: 1/1/2027, 6:00:26 PM
1class Solution:
2    def removeDuplicates(self, nums: List[int]) -> int:
3        slow = 0
4
5        for fast in range(len(nums)):
6            if nums[slow] != nums[fast]:
7                slow += 1
8            nums[slow] = nums[fast]
9        return slow + 1
10      
11            