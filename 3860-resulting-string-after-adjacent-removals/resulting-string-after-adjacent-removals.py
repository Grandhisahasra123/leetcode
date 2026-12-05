class Solution:
    def resultingString(self, s: str) -> str:
        st=[]
        for ch in s:
            if st and (ord(st[-1])-ord(ch))%26==1 or st and (ord(ch)-ord(st[-1]))%26==1:
                st.pop()
            else:
                st.append(ch)
        return ''.join(st)