class Solution:
    def average(self, salary: list[int]) -> float:
    
        minimum = min(salary)
        maximum = max(salary)

        total = sum(salary) - minimum - maximum

        return total / (len(salary) - 2)