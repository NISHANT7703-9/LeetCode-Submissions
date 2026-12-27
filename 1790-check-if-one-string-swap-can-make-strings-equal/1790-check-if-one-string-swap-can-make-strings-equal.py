class Solution:
    def areAlmostEqual(self, s1: str, s2: str) -> bool:


        d = {}

        for i in range(len(s1)):
            if s1[i] != s2[i]:
                d[i] = (s1[i], s2[i])

        if len(d) == 0:
            return True

        if len(d) != 2:
            return False

        keys = list(d.keys())

        return (d[keys[0]][0] == d[keys[1]][1] and
                d[keys[0]][1] == d[keys[1]][0])
        