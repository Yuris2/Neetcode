class Solution:
    def __init__(self):
        self.res = ""
        self.maxLength = 0

    def _palindrome(self, l, r, s):
        while l >= 0 and r < len(s) and s[l] == s[r]:
            if (r - l + 1) > self.maxLength:
                self.maxLength = (r - l + 1)
                self.res = s[l:r+1]
            l,r = l - 1, r + 1

    def longestPalindrome(self, s: str) -> str:
        for i in range(len(s)):
            self._palindrome(i,i,s)
            self._palindrome(i,i + 1,s)
        
        return self.res



        