class Solution:
    def digitCount(self, num: str) -> bool:

        freq = {}

        # Count frequency of each digit
        for ch in num:
            freq[ch] = freq.get(ch, 0) + 1

        # Check every index
        for i in range(len(num)):
            if freq.get(str(i), 0) != int(num[i]):
                return False

        return True
        