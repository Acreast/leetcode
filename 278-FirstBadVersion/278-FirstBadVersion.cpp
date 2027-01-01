// Last updated: 1/1/2027, 11:43:01 PM
1// The API isBadVersion is defined for you.
2// bool isBadVersion(int version);
3
4class Solution {
5public:
6    int firstBadVersion(int n) {
7        long l = 1;
8        long r = n;
9
10        while (l < r) {
11            long mid = l + (r - l) / 2;
12            if (isBadVersion(mid)) {
13                r = mid;
14            } else {
15                l = mid + 1;
16            }
17        }
18
19        return (int)l;
20    }
21};