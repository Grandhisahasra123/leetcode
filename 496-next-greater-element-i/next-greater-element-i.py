class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        n=len(nums2)
        ans=[-1]*n
        st=[]
        for i in range(n-1,-1,-1):
            while st and st[-1]<=nums2[i]:
                st.pop()
            if st:
                ans[i]=st[-1]
            st.append(nums2[i])
        d=dict(zip(nums2,ans))
        c=[]
        for i in nums1:
            c.append(d[i])
        return c
