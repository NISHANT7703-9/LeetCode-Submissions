class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:


        ans = set()

        for num in bulbs:
            if num in ans:
                ans.remove(num)
            else:
                ans.add(num)

        return sorted(ans)
        