class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        d={}
        for i in s:
            d[i]=d.get(i,0)+1
        c=0
        while(len(d)>k):
            m=float('inf')
            for key,v in d.items():
                if m>v:
                    r=key
                    m=v
            c+=m
            d.pop(r)
        return c