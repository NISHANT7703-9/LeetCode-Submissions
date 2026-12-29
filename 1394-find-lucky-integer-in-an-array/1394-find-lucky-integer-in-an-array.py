class Solution:
    def findLucky(self, arr: list[int]) -> int:
        d={}
        for i in arr:
            if i in d:
                d[i]+=1
            else:
                d[i]=1
        li=[]
        for key,value in d.items():
            if value==key:
                li.append(value)
        if len(li)==0:
            return -1
        return max(li)

        