class Solution:
    def minCosts(self, cost: List[int]) -> List[int]:

        answer = []
        minimum = float('inf')

        for i in range(len(cost)):
            minimum = min(minimum, cost[i])
            answer.append(minimum)

        return answer
        