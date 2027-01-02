class Solution:
    def secondHighest(self, s: str) -> int:
        ans=[]
        for i in s:
            if i.isdigit() and i not in ans:
                ans.append(i)
        ans=sorted(ans)
        if len(ans)>=2:
            return int(ans[-2])
        return -1