class Solution:
    def sumOddLengthSubarrays(self, arr: list[int]) -> int:
   
        # a = sum(arr)
        # length = 3

        # while length <= len(arr):
        #     i = 0

        #     while i + length <= len(arr):
        #         b = arr[i:i+length]
        #         a += sum(b)
        #         i += 1

        #     length += 2

        # return a

        n = len(arr)
        ans = 0

        for i in range(n):
            left = i + 1
            right = n - i

            total = left * right
            odd = (total + 1) // 2

            ans += arr[i] * odd

        return ans