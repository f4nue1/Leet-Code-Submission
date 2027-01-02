# Last updated: 1/1/2027, 10:00:15 PM
1class Solution:
2    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
3        dic = {}
4
5        for word in strs:
6            key = "".join(sorted(word))
7
8            if key not in dic:
9                dic[key] = []
10            dic[key].append(word)
11        return list(dic.values())
12
13       