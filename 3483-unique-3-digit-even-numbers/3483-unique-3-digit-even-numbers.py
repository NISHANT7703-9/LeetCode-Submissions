class Solution:
    def totalNumbers(self, digits: List[int]) -> int:
   
        res = 0

        for num in range(100, 1000, 2):
            a = num // 100
            b = (num // 10) % 10
            c = num % 10

            temp = digits.copy()

            for x in [a, b, c]:
                if x in temp:
                    temp.remove(x)
                else:
                    break
            else:
                res += 1

        return res
        