class Solution:
    def secondHighest(self, s: str) -> int:

        li = []

        for i in s:
            if i.isdigit():
                li.append(int(i))

        li = sorted(set(li), reverse=True)

        if len(li) < 2:
            return -1

        return li[1]
        