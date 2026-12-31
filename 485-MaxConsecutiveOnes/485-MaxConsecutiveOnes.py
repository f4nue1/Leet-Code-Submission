# Last updated: 12/30/2026, 10:02:08 PM
1class Solution:
2    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
3        count = 0
4        ans = 0
5
6        for num in nums:
7            if num == 1:
8                count += 1
9                ans = max(ans, count)
10            else:
11                count = 0
12        return ans
13            