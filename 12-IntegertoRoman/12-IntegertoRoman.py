# Last updated: 12/30/2026, 10:19:23 PM
1class Solution:
2    def intToRoman(self, num: int) -> str:
3        myList = [
4        (1000, "M"),
5        (900, "CM"),
6        (500, "D"),
7        (400, "CD"),
8        (100, "C"),
9        (90, "XC"),
10        (50, "L"),
11        (40, "XL"),
12        (10, "X"),
13        (9, "IX"),
14        (5, "V"),
15        (4, "IV"),
16        (1, "I")
17         ]
18        ans = ""
19    
20        for value, symbol in myList:
21            while num >= value:
22                num -= value
23                ans += symbol
24        return ans