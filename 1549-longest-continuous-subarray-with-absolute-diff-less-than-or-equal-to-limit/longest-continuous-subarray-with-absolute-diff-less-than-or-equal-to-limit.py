class Solution:
    def longestSubarray(self, nums: list[int], limit: int) -> int:
        mini=deque()
        maxi=deque()
        l,ans=0,0
        for r in range(len(nums)):
            while maxi and maxi[-1]<nums[r]:
                maxi.pop()
            maxi.append(nums[r])
            while mini and mini[-1]>nums[r]:
                mini.pop()
            mini.append(nums[r])
            while maxi[0]-mini[0]>limit:
                if nums[l]==maxi[0]:
                    maxi.popleft()
                if nums[l]==mini[0]:
                    mini.popleft()
                l+=1
            ans=max(ans,r-l+1)
        return ans
        
              