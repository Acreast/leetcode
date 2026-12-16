# Last updated: 12/17/2026, 1:34:54 AM
1class Solution:
2    def longestSubarray(self, nums: List[int]) -> int:
3        n = len(nums)
4        left, right = [1] * n, [1] * n  # the non-decreasing run that ends at i, that starts at i
5        for i in range(1, n):
6            if nums[i - 1] <= nums[i]:
7                left[i] = left[i - 1] + 1
8        for i in range(n - 2, -1, -1):
9            if nums[i] <= nums[i + 1]:
10                right[i] = right[i + 1] + 1
11
12        ans = min(max(left) + 1, n)  # a whole run and one replaced neighbour
13        for i in range(1, n - 1):
14            if nums[i - 1] <= nums[i + 1]:  # nums[i] replaced: two runs glued together
15                ans = max(ans, left[i - 1] + 1 + right[i + 1])
16
17        return ans