class Solution:
    def numDistinct(self, s: str, t: str) -> int:
        cache = [[-1] * (len(t) + 1) for _ in range(len(s) + 1)]
        def dp(i,j):
            if j >= len(t):
                return 1
            if i >= len(s):
                return 0
            if cache[i][j] != -1:
                return cache[i][j]

            c1,c2 = 0,0
            if s[i] == t[j]:
                c1 = dp(i + 1, j + 1)   
            c2 =  dp(i + 1,j)

            cache[i][j] = c1 + c2
            return c1 + c2
        
        return dp(0,0)



        