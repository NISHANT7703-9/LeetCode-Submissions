class Solution:
    def divisorSubstrings(self, num: int, k: int) -> int:
        count=0
        for i in range(len(str(num))-k+1):
            sub=int(str(num)[i:i+k])

            if sub!=0 and num%sub==0:
                count+=1
        return count
        