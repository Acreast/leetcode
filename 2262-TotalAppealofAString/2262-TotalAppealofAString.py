# Last updated: 12/24/2026, 12:54:28 AM
1class Solution:
2    def appealSum(self, s: str) -> int:
3        last = [0] * 26
4        cur = ans = 0
5        for i, ch in enumerate(s):
6            c = ord(ch) - 97
7            cur += i + 1 - last[c]
8            ans += cur
9            last[c] = i + 1
10        return ans