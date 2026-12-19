class Solution:
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:
        n,m,p = len(s1), len(s2), len(s3)

        if n + m != p:
            return False
        
        cache = [[-1] * (n + 1) for _ in range(m + 1)]
        
        def dp(i,j):
            if i >= n and j >= m:
                return True
            if cache[i][j] != -1:
                return cache[i][j]
            
            res = False

            if i < n and s1[i] == s3[i + j]:
                res = dp(i + 1, j)
            if j < m and s2[j] == s3[i + j]:
                res = res or dp(i, j + 1)
            
            cache[i][j] = res
            return res
        
        return dp(0,0)
        