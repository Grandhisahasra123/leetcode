def check(s,p,rem,mid):
    s = list(s)
    for i in range(mid):
        s[rem[i]] =""
    j = 0
    for ch in s:
        if j < len(p) and ch == p[j]:
            j += 1
    return j == len(p)
class Solution:
    def maximumRemovals(self, s: str, p: str, removable: list[int]) -> int:
        low=0
        high=len(removable)
        while low<high:
            mid=(low+high+1)//2
            if check(s,p,removable,mid):
                low=mid
            else:
                high=mid-1
        return low