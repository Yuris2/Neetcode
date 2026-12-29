class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        cache = [[-1] * amount for _ in range(len(coins) + 1)]
        def dp(i,total):
            if total == amount:
                return 1
            if i >= len(coins) or total > amount:
                return 0
            if cache[i][total] != -1:
                return cache[i][total]
            
            #Add coin to total
            c1 = dp(i, total + coins[i])
            #Skip coin
            c2 = dp(i + 1, total)

            cache[i][total] = c1 + c2
            return c1 + c2
        
        return dp(0,0)

        