class Solution:
    def replaceDigits(self, s: str) -> str:
        l=list(s)
        for i in range(len(l)):
            if i%2!=0:
                l[i]=chr(int(s[i])+ord(s[i-1]))
        return ''.join(l)