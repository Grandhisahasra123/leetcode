class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        i=0
        nums.sort()
        s=set()
        while i<len(nums)-2:
            j,k=i+1,len(nums)-1
            target= -nums[i]
            while j<k:
                total=nums[j]+nums[k]
                if total==target:
                    s.add((nums[i],nums[j],nums[k]))
                    j+=1
                    k-=1
                elif total<target:
                    j+=1
                else:
                    k-=1
            i+=1
        return [list(x) for x in s]