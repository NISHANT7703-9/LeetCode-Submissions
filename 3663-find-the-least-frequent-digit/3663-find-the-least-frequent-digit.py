class Solution:
    def getLeastFrequentDigit(self, n: int) -> int:

        freq = {}

        for digit in str(n):
            freq[int(digit)] = freq.get(int(digit), 0) + 1

        ans = 0
        mini = float('inf')

        for digit, count in freq.items():
            if count < mini:
                mini = count
                ans = digit

            elif count == mini:
                ans = min(ans, digit)

        return ans