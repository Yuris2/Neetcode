class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        if sum(nums) % 2 != 0:
            return False
        
        target = sum(nums) // 2
        cache = [[-1] * (target + 1) for _ in range(len(nums) + 1)]

        def dp(i,total):
            if total == target:
                return True
            if total > target or i >= len(nums):
                return False
            if cache[i][total] != -1:
                return cache[i][total]
            
            c1 = dp(i + 1, total + nums[i])
            c2 = dp(i + 1, total)

            cache[i][total] = c1 or c2
            return c1 or c2
        
        return dp(0,0)


        