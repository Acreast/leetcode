# Last updated: 12/5/2026, 12:36:04 AM
1class Solution:
2    def firstMatchingIndex(self, s: str) -> int:
3        n = len(s)
4        for i in range(len(s)//2):
5            if s[i] == s[n - i - 1]:
6                return i
7        if n % 2 != 0:
8            return len(s)//2
9        return -1