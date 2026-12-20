# Last updated: 12/21/2026, 1:13:21 AM
1class Solution:
2    def subArrayRanges(self, nums: list[int]) -> int:
3        res = 0
4        for i in range(len(nums)):
5            low = high = nums[i]
6            for j in range(i + 1, len(nums)):
7                low = min(low, nums[j])
8                high = max(high, nums[j])
9                res += high - low
10
11        return res