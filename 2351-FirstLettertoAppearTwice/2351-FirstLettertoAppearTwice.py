# Last updated: 12/30/2026, 9:34:00 PM
1class Solution:
2    def repeatedCharacter(self, s: str) -> str:
3        seen = set()
4
5        for l in s:
6            if l in seen:
7                return l
8            seen.add(l)
9
10        return ""