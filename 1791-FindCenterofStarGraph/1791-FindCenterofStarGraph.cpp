// Last updated: 1/1/2027, 12:42:17 AM
1class Solution {
2public:
3    int findCenter(vector<vector<int>>& edges) {
4        int num1 = edges[0][0];
5        int num2 = edges[0][1];
6        
7        if (num1 == edges[1][0] || num1 == edges[1][1]){
8            return num1;
9        }
10        return num2;
11    }
12};