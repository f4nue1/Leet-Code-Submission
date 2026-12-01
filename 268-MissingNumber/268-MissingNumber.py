# Last updated: 12/1/2026, 12:31:09 AM
1class Solution:
2    def missingNumber(self, nums: List[int]) -> int:
3       for i in range(0, len(nums)+1):
4        if i not in nums:
5            return i
6    
7