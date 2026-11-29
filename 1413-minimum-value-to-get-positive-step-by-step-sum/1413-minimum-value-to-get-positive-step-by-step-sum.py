class Solution:
    def minStartValue(self, nums: list[int]) -> int:
        total=0
        min_sum=0
        for num in nums:
            total+=num
            min_sum=min(total,min_sum)
        return 1-min_sum

        