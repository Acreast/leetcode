# Last updated: 12/7/2026, 1:24:12 AM
1class Solution:
2    def validArrangement(self, pairs: List[List[int]]) -> List[List[int]]:
3        graph = defaultdict(deque)
4        in_degree = defaultdict(int)
5        out_degree = defaultdict(int)
6
7        for start, end in pairs:
8            graph[start].append(end)
9            out_degree[start] += 1
10            in_degree[end] += 1
11        
12        start_node = pairs[0][0]
13        for node in graph:
14            if out_degree[node] > in_degree[node]:
15                start_node = node
16                break
17        
18        stack = [start_node]
19        result = []
20
21        while stack:
22            while graph[stack[-1]]:
23                next_node = graph[stack[-1]].popleft()
24                stack.append(next_node)
25            result.append(stack.pop())
26
27        result.reverse()
28        return [[result[i], result[i + 1]] for i in range(len(result) - 1)]