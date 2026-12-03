class Solution:
    def isPowerOfThree(self, n: int) -> bool:
     
        # i = 1

        # while i < n:
        #     i = i * 3

        # return i == n

        if n <= 0:
            return False

        while n % 3 == 0:
            n = n // 3

        return n == 1