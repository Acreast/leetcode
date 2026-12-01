# Last updated: 12/2/2026, 12:32:53 AM
1class Solution:
2    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
3        ab, ac, bc, abc = lcm(a, b), lcm(a, c), lcm(b, c), lcm(a, b, c)
4
5        def count(x) -> int:  # ugly numbers up to x
6            return x // a + x // b + x // c - x // ab - x // bc - x // ac + x // abc
7
8        x = n * abc // count(abc)  # every abc numbers hold count(abc) ugly ones, evenly enough
9        x = max(x // a * a, x // b * b, x // c * c)  # the last ugly number up to x
10        have = count(x)
11        while have < n:  # too few: step to the next ugly number
12            x = min(x - x % a + a, x - x % b + b, x - x % c + c)
13            have += 1
14        while have > n:  # too many: step back to the previous one
15            x -= 1
16            x = max(x // a * a, x // b * b, x // c * c)
17            have -= 1
18        return x