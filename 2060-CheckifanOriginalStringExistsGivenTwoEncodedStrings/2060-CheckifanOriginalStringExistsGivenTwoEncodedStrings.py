# Last updated: 12/22/2026, 12:52:29 AM
1class Solution:
2    def possiblyEquals(self, s1: str, s2: str) -> bool:
3        n1, n2 = len(s1), len(s2)
4
5        def numbers(s, i):  # every way to read a number from i
6            return [(k, int(s[i:k])) for k in range(i + 1, min(i + 3, len(s)) + 1) if s[i:k].isdigit()]
7
8        @cache
9        def solve(i, j, d):  # d > 0: s1 is ahead by d unknown letters, d < 0: s2 is
10            if i == n1 and j == n2:
11                return d == 0
12            if i < n1 and s1[i].isdigit():
13                return any(solve(k, j, d + v) for k, v in numbers(s1, i))
14            if j < n2 and s2[j].isdigit():
15                return any(solve(i, k, d - v) for k, v in numbers(s2, j))
16            if d < 0:
17                return i < n1 and solve(i + 1, j, d + 1)  # a letter of s1 fills an unknown of s2
18            if d > 0:
19                return j < n2 and solve(i, j + 1, d - 1)
20            return i < n1 and j < n2 and s1[i] == s2[j] and solve(i + 1, j + 1, 0)  # two known letters meet
21
22        return solve(0, 0, 0)