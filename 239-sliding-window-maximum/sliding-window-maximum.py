class Solution:
    def maxSlidingWindow(self, nums: list[int], k: int) -> list[int]:
        d=deque()
        maxi=[]
        l=0
        for r in range(len(nums)):
            while d and nums[r]>d[-1]:
                d.pop()
            d.append(nums[r])
            if (r-l+1)==k:
                maxi.append(d[0])
                if nums[l]==d[0]:
                    d.popleft()
                l+=1
        return maxi