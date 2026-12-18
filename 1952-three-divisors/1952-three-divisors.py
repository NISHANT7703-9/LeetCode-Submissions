class Solution:
    def isThree(self, n: int) -> bool:


        # count = 0

        # for i in range(1, n+1):

        #     if n % i == 0:
        #         count += 1

        # return count
   

        root = int(n ** 0.5)

        if root * root != n:
            return False

        for i in range(2, root):
            if root % i == 0:
                return False

        return root > 1
    
        