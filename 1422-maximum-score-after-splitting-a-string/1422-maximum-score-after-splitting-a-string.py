class Solution:
    def maxScore(self, s: str) -> int:


        left = 0
        right = 0
        ans = 0

        for i in range(len(s)):
            if s[i] == '1':
                right += 1

        for i in range(len(s) - 1):
            if s[i] == '0':
                left += 1
            else:
                right -= 1

            score = left + right

            if score > ans:
                ans = score

        return ans

        