// Last updated: 12/30/2026, 2:17:05 AM
1class Solution {
2public:
3    int maxProfit(int n, vector<vector<int>>& edges, vector<int>& score) {
4        vector<int> pre(n, 0);
5        for (auto& e : edges) {
6            pre[e[1]] |= (1 << e[0]);
7        }
8        int N = 1 << n;
9        vector<int> dp(N, -1);
10        dp[0] = 0;
11        for (int mask = 0; mask < N; mask++) {
12            if (dp[mask] < 0) continue;
13            int pos = __builtin_popcount(mask) + 1;
14            for (int i = 0; i < n; i++) {
15                if (mask & (1 << i)) continue;
16                if ((pre[i] & mask) != pre[i]) continue;
17                int nmask = mask | (1 << i);
18                dp[nmask] = max(dp[nmask], dp[mask] + score[i] * pos);
19            }
20        }
21        return dp[N - 1];
22    }
23};