class Solution:
    def smallestAbsent(self, nums: List[int]) -> int:

        avg = sum(nums) / len(nums)
        s = set(nums)

        ans = max(1, int(avg) + 1)

        while ans in s:
            ans += 1

        return ans