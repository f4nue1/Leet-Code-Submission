# Last updated: 1/1/2027, 9:42:54 PM
1class Solution:
2    def sortedSquares(self, nums: List[int]) -> List[int]:
3        ans = []
4        l = 0
5        r = len(nums) - 1
6
7        while l <= r:
8            if nums[l] * nums[l] > nums[r] * nums[r]:
9                ans.append(nums[l] * nums[l])
10                l += 1
11            else:
12                ans.append(nums[r] * nums[r])
13                r -= 1
14        
15        return ans[::-1]