class Solution:
    def checkDivisibility(self, n: int) -> bool:
        a=0
        b=1
        c=str(n)
        for i in range(len(c)):
            a+=int(c[i])
            b*=int(c[i])
        d=a+b
        return n%d==0
        