class Solution:
    def backspaceCompare(self, s: str, t: str) -> bool:
        l1=[]
        l2=[]
        for i in s:
            if i=="#":
                if l1:
                    l1.pop()
        
            else:
                l1.append(i)
        for i in t:
            if i=="#":
                if l2:
                    l2.pop()
        
            else:
                l2.append(i)
        return l1==l2