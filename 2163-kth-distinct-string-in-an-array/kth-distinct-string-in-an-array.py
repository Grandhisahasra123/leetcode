class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        d={}
        for i in arr:
            if i not in d:
                d[i]=1
            else:
                d[i]+=1
        c=0
        for key,v in d.items():
            if v==1:
                c+=1
                if c==k:
                    return key
        return ''