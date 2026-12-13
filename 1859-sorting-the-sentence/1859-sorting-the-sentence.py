class Solution:
    def sortSentence(self, s: str) -> str:

        words = s.split()

        words.sort(key=lambda x: x[-1])

        ans = []

        for word in words:
            ans.append(word[:-1])

        return " ".join(ans)        
        