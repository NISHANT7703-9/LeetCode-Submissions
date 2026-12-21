class Solution:
    def isCovered(self, ranges: list[list[int]], left: int, right: int) -> bool:

        s = set()

        for start, end in ranges:
            for i in range(start, end + 1):
                s.add(i)

        for i in range(left, right + 1):
            if i not in s:
                return False

        return True