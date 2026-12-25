# Last updated: 12/26/2026, 12:57:10 AM
1class Solution:
2    def flipLights(self, n: int, m: int) -> int:
3        if m == 0 or n == 0:
4            return 1
5        if n == 1:
6            return 2
7        if n == 2:
8            return 3 if m == 1 else 4
9        if m == 1:
10            return 4
11        return 7 if m == 2 else 8