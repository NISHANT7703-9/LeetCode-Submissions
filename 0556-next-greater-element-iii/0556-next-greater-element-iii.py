class Solution:
    def nextGreaterElement(self, n: int) -> int:



        digits = list(str(n))
        length = len(digits)

        # Step 1: Find pivot
        i = length - 2

        while i >= 0 and digits[i] >= digits[i + 1]:
            i -= 1

        # No greater permutation exists
        if i == -1:
            return -1

        # Step 2: Find the smallest greater digit from right
        j = length - 1

        while digits[j] <= digits[i]:
            j -= 1

        # Swap
        digits[i], digits[j] = digits[j], digits[i]

        # Step 3: Reverse the suffix
        digits[i + 1:] = reversed(digits[i + 1:])

        # Convert to integer
        ans = int(''.join(digits))

        # Check 32-bit signed integer limit
        if ans > 2**31 - 1:
            return -1

        return ans
