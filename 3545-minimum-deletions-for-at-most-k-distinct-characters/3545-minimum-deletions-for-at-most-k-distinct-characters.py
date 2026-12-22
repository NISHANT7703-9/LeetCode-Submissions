class Solution:
    def minDeletion(self, s: str, k: int) -> int:


        freq = {}

        for i in s:
            freq[i] = freq.get(i, 0) + 1

        if len(freq) <= k:
            return 0

        values = sorted(freq.values())

        ans = 0

        for i in range(len(freq) - k):
            ans += values[i]

        return ans
        