class Solution:
    def largestGoodInteger(self, num: str) -> str:
        a = []

        for i in range(len(num)-2):
            if num[i] == num[i+1] == num[i+2]:
                a.append(num[i] * 3)

        if len(a) == 0:
            return ""

        return max(a)