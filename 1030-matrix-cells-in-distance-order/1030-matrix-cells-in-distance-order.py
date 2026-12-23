class Solution:
    def allCellsDistOrder(self, rows: int, cols: int, rCenter: int, cCenter: int) -> list[list[int]]:


        ans = []

        for i in range(rows):
            for j in range(cols):

                d = abs(i - rCenter) + abs(j - cCenter)

                ans.append([d, i, j])

        ans.sort()

        result = []

        for x in ans:
            result.append([x[1], x[2]])

        return result
        