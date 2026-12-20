class Solution:
    def countBits(self, n: int) -> List[int]:
        dp = [0] * (n + 1)
        #0000 => 0 0
        #0001 => 1 1
        #0010 => 1 2
        #0011 -> 2 3
        #0100 => 1 4
        #0101 => 2
        mostRecent = 1

        for i in range(1,n + 1):
            if i == mostRecent * 2:
                mostRecent = i
            dp[i] = dp[i - mostRecent] + 1
        
        return dp

        