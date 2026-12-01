def check(b,m,k,mid):
    c,boq=0,0
    for i in b:
        if i<=mid:
            c+=1
        else:
            boq+=c//k
            c=0
    boq+=c//k
    return boq>=m
class Solution:
    def minDays(self, bloomDay: list[int], m: int, k: int) -> int:
        low=min(bloomDay)
        high=max(bloomDay)
        if len(bloomDay)<m*k:
            return -1
        while low<high:
            mid=(low+high)//2
            if check(bloomDay,m,k,mid):
                high=mid
            else:
                low=mid+1
        return low