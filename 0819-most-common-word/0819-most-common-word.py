class Solution:
    def mostCommonWord(self, paragraph: str, banned: list[str]) -> str:

        paragraph = paragraph.lower()
        words = ""
        arr = []

        for i in paragraph:
            if i.isalpha():
                words += i
            else:
                if words:
                    arr.append(words)
                    words = ""

        if words:
            arr.append(words)

        d = {}

        for i in arr:
            if i not in banned:
                d[i] = d.get(i, 0) + 1

        a = sorted(d, key=lambda x: d[x], reverse=True)

        return a[0]
        