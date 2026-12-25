class Solution:
    def longestPalindrome(self, s: str) -> str:
        res = ""
        maxLength = 0

        def _palindrome(l, r):
            nonlocal res, maxLength
            while l >= 0 and r < len(s) and s[l] == s[r]:
                if (r - l + 1) > maxLength:
                    maxLength = (r - l + 1)
                    res = s[l:r+1]
                l,r = l - 1, r + 1
        
        for i in range(len(s)):
            _palindrome(i,i)
            _palindrome(i,i + 1)
        
        return res



        