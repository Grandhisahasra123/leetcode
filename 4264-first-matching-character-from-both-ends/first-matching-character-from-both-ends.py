class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        n=len(s)
        for i in range(n):
            if s[n-i-1] not in s or s[i]==s[n-i-1]:
                return i
        return -1