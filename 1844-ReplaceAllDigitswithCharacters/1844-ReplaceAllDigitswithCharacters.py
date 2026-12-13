# Last updated: 12/13/2026, 10:48:05 PM
1class Solution:
2    def replaceDigits(self, s: str) -> str:
3        res = ""
4        prev_char = ""
5        for c in s:
6            if c.isnumeric():
7                alphabet = chr((ord(prev_char) + int(c)))
8                if ord(alphabet) > ord('z'):
9                    alphabet = chr(ord(alphabet) - 26)
10                res += alphabet
11            else:
12                res += c
13                prev_char = c
14
15        return res
16        