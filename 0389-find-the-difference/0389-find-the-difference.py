from collections import Counter

class Solution:
    def findTheDifference(self, s: str, t: str) -> str:
        # a = Counter(t) - Counter(s)
        # return next(iter(a))

        
        d = {}

        for i in s:
            d[i] = d.get(i, 0) + 1

        for j in t:
            if j not in d or d[j] == 0:
                return j
            d[j] -= 1
        
        