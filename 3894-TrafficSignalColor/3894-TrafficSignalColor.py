# Last updated: 12/27/2026, 8:36:40 PM
1class Solution:
2    def trafficSignal(self, timer: int) -> str:
3        if timer == 0:
4            return "Green"
5        if timer == 30:
6            return "Orange"
7        if timer > 30 and timer <= 90:
8            return "Red"
9        return "Invalid"