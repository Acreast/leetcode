# Last updated: 12/3/2026, 12:43:13 AM
1class DSU:
2    def __init__(self, n: int):
3        self.parent = list(range(n))
4        self.rank = [0] * n
5
6    def find(self, x: int) -> int:
7        parent = self.parent
8        while parent[x] != x:
9            parent[x] = x = parent[parent[x]]
10        return x
11
12    def union(self, x: int, y: int) -> None:
13        x, y = self.find(x), self.find(y)
14        if x == y:
15            return
16        if self.rank[x] < self.rank[y]:
17            x, y = y, x
18        self.parent[y] = x  # lower tree goes under the higher one
19        if self.rank[x] == self.rank[y]:
20            self.rank[x] += 1
21
22
23class Solution:
24    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
25        dsu = DSU(len(s))
26        for x, y in pairs:
27            dsu.union(x, y)
28
29        root = list(map(dsu.find, range(len(s))))  # root[i]: the root of i's group
30        letters = defaultdict(list)  # letters[root]: the letters of its group
31        for r, ch in zip(root, s):
32            letters[r].append(ch)
33        for chars in letters.values():
34            chars.sort(reverse=True)  # the smallest letter ends on top
35        return ''.join(letters[r].pop() for r in root)