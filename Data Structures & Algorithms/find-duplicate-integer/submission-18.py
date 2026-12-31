class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        #Treat the nums s.t = index => index
        #Find the cycle with fast and slow pointer
        slow, fast = 0, 0

        while True:
            slow = nums[slow]
            fast = nums[nums[fast]]

            if slow == fast:
                break
        
        slow2 = 0

        while True:
            slow = nums[slow]
            slow2 = nums[slow2]

            if slow == slow2:
                return slow2
        
        return -2e9
        