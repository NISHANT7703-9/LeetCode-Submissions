class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        li=[]
        d={}
        for i in edges:
            for j in i:
                li.append(j)
        for i in li:
            if i in d:
                d[i]+=1
            
            else:

                d[i]=1
        for i in d:
            if d[i]==len(edges):
                return i
