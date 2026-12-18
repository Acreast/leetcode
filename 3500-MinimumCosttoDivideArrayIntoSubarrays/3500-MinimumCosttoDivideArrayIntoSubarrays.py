# Last updated: 12/19/2026, 1:52:16 AM
1class Solution:
2    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
3        n = len(nums)
4        N = [0, *accumulate(nums)]  # N[i] = sum(nums[:i])
5        S = [*accumulate(cost[::-1])][::-1]  # S[i] = sum(cost[i:])
6
7        dp = [0] * (n + 1)
8        for j in range(1, n + 1):
9            dp[j] = min(dp[i] + (N[j] - N[i] + k) * S[i] for i in range(j))
10
11        return dp[n]