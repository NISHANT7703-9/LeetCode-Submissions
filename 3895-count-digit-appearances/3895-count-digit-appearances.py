class Solution:
    def countDigitOccurrences(self, nums: list[int], digit: int) -> int:

        total = 0

        for num in nums:
            for ch in str(num):
                if int(ch) == digit:
                    total += 1

        return total
        