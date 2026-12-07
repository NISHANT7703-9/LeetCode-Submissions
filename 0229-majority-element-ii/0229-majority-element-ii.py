class Solution:
    def majorityElement(self, nums: list[int]) -> list[int]:
    
        n = len(nums)
        d = {}

        for I in range(n):
            if nums[I] in d:
                d[nums[I]] += 1
            else:
                d[nums[I]] = 1

        ans = []

        for I in d:
            if d[I] > n // 3:
                ans.append(I)

        return ans
        