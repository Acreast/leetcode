// Last updated: 12/31/2026, 1:10:24 AM
1class Solution {
2public:
3    string kthDistinct(vector<string>& arr, int k) {
4       std::vector<string> cache = {};
5       std::unordered_set<string> s = {};
6       std::unordered_set<string> black_list = {};
7
8        for (auto& c: arr) {
9            if (s.contains(c)){
10                black_list.insert(c);
11                continue;
12            }
13            s.insert(c);
14        }
15
16        for (auto& c: arr) {
17            if (black_list.contains(c)){
18                continue;
19            }
20            cache.push_back(c);
21        }
22
23        if (std::size(cache) < k) {
24            return "";
25        }
26        return cache[k - 1];
27    }
28};