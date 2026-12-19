# Last updated: 12/20/2026, 1:13:25 AM
1class Solution:
2    def isPrefixString(self, s: str, words: list[str]) -> bool:
3        prefix = ""
4        for w in words:
5            prefix += w
6            if prefix == s:
7                return True
8            if len(prefix) >= len(s):
9                return False
10        return False