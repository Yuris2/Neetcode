import collections
class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        q = deque()
        l = 0
        res = []

        for r in range(len(nums)):
            while q and nums[r] > nums[q[-1]]:
                q.pop()
            q.append(r)

            while q[0] < l:
                q.popleft()

            if (r - l + 1) == k:
                res.append(nums[q[0]])
                l += 1
        
        return res
            

        