# Last updated: 12/6/2026, 12:31:14 AM
1# the two neighbours of every letter
2near = {ch: {ascii_lowercase[i - 1], ascii_lowercase[i - 25]} for i, ch in enumerate(ascii_lowercase)}
3
4
5class Solution:
6    def resultingString(self, s: str) -> str:
7        stack = ['']
8        for ch in s:
9            if stack[-1] in near[ch]:
10                stack.pop()
11            else:
12                stack.append(ch)
13        return ''.join(stack)