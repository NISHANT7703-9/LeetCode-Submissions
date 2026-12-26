class Solution:
    def maxFreqSum(self, s: str) -> int:

        freq = {}

        for ch in s:
            freq[ch] = freq.get(ch, 0) + 1

        maxVowel = 0
        maxConsonant = 0

        vowels = "aeiou"

        for ch, count in freq.items():
            if ch in vowels:
                maxVowel = max(maxVowel, count)
            else:
                maxConsonant = max(maxConsonant, count)

        return maxVowel + maxConsonant

        