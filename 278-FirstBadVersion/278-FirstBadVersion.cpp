// Last updated: 1/1/2027, 11:25:44 PM
1// The API isBadVersion is defined for you.
2// bool isBadVersion(int version);
3
4class Solution {
5public:
6    int firstBadVersion(int n) {
7        long l = 0;
8        long r = (long)n;
9
10        if (n < 2) {
11            if (isBadVersion(1)){
12                return 1;
13            }
14            return 2;
15        }
16
17        while (true) {
18            long mid = (l + r) / 2;
19            if (isBadVersion(mid)) {
20                if (!isBadVersion(mid - 1)) {
21                    return mid;
22                }
23                r = mid - 1;
24            } else {
25                l = mid + 1;
26            }
27        }
28
29        return 0;
30    }
31};