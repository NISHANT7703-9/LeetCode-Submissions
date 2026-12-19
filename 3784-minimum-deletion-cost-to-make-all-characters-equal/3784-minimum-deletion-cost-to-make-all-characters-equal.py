class Solution:
    def minCost(self, s: str, cost: List[int]) -> int:

        freq = {}
        total = 0

        for i in range(len(s)):
            total += cost[i]

            if s[i] not in freq:
                freq[s[i]] = cost[i]
            else:
                freq[s[i]] += cost[i]

        return total - max(freq.values())
        