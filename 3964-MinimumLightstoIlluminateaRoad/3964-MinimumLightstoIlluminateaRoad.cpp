// Last updated: 12/29/2026, 12:44:52 AM
1class Solution {
2public:
3    int minLights(vector<int>& lights) {
4        int n = lights.size();
5        vector<int> diff(n + 1, 0);
6        for (int i = 0; i < n; i ++) {
7            if (lights[i] > 0) {
8                int L = max(0, i - lights[i]);
9                int R = min(n - 1, i + lights[i]);
10
11                diff[L]++;
12                diff[R + 1]--;
13            }
14        }
15        vector<bool> covered(n, false);
16        int cur = 0;
17        for (int i = 0; i < n; ++i) {
18            cur += diff[i];
19            covered[i] = cur > 0;
20        }
21        int ans = 0;
22        int i = 0;
23        while (i < n) {
24            if (covered[i]) {
25                ++ i;
26                continue;
27            }
28            int place = min(n - 1, i + 1);
29            ++ans;
30            int right = min(n - 1, place + 1);
31            i = right + 1;
32        }
33        return ans;
34    }
35};