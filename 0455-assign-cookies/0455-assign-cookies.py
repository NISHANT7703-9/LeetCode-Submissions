class Solution:
    def findContentChildren(self, g: list[int], s: list[int]) -> int:

        # if not s:
        #     return 0

        # li = []
        # s.sort()

        # for i in g:
        #     for j in s:
        #         if i <= j:
        #             li.append(j)
        #             s.remove(j)
        #             break

        # return len(li)


        g.sort()
        s.sort()

        li = []
        j = 0

        for i in g:
            while j < len(s):
                if i <= s[j]:
                    li.append(s[j])
                    j += 1
                    break
                j += 1

        return len(li)