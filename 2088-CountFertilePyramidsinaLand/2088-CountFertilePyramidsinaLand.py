# Last updated: 12/15/2026, 12:17:39 AM
1class Solution:
2    def countPyramids(self, grid: list[list[int]]) -> int:
3        def count(G: list[list[int]]) -> int:
4            ans, prv = 0, [0] * len(G[0])
5            for row in G:
6                cur = row[:]
7                for c in range(1, len(row) - 1):
8                    if row[c]:
9                        above = min(prv[c - 1], prv[c], prv[c + 1])
10                        cur[c] += above
11                        ans += above
12                prv = cur
13
14            return ans
15
16        return count(grid) + count(grid[::-1])