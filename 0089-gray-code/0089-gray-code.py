class Solution:
    def grayCode(self, n: int) -> list[int]:


        ans = []

        for i in range(2 ** n):

            num = i ^ (i >> 1)

            ans.append(num)

        return ans
        