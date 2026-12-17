# Last updated: 12/18/2026, 1:18:58 AM
1class Solution:
2    def longestArithmetic(self, nums: List[int]) -> int:
3        d = [nan, *(b - a for a, b in pairwise(nums)), nan]  # sentinels
4        m = len(d)
5
6        left, right = [1] * m, [1] * m
7        for j in range(1, m):
8            if d[j] == d[j - 1]:
9                left[j] = left[j - 1] + 1
10        for j in range(m - 2, -1, -1):
11            if d[j] == d[j + 1]:
12                right[j] = right[j + 1] + 1
13
14        ans = max(left) + 1  # a run and one free difference
15        for j in range(1, m - 2):
16            s = d[j] + d[j + 1]  # j replaced: both difs become s / 2
17            l = left[j - 1] if 2 * d[j - 1] == s else 0
18            r = right[j + 2] if 2 * d[j + 2] == s else 0
19            ans = max(ans, l + 2 + r)
20
21        return min(ans, len(nums) - 1) + 1