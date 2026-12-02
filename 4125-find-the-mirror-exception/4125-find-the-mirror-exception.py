class Solution:
    def findMirrorException(self, nums: list[int]) -> int:
        for i in nums:
            a=str(i)
            if int(a[::-1]) not in  nums:
                return i
        return -1

        