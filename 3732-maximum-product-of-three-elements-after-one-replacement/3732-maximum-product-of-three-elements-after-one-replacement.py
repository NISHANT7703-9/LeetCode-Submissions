class Solution:
    def maxProduct(self, nums: List[int]) -> int:


        nums.sort()
        n = len(nums)

        # Maximum absolute product of any two elements
        max_pair = max(
            abs(nums[0] * nums[1]),
            abs(nums[0] * nums[-1]),
            abs(nums[-2] * nums[-1])
        )

        ans = max_pair * 100000

        # Replacement is not selected
        if n >= 4:
            ans = max(ans, nums[-1] * nums[-2] * nums[-3])
            ans = max(ans, nums[0] * nums[1] * nums[-1])

        return ans
