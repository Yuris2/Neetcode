import collections
class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        count = set(nums)

        res = 0

        for n in count:
            if (n - 1) not in count:
                length = 1
                nxt = n + 1

                while nxt in count:
                    length += 1
                    nxt += 1
                
                res = max(length, res)
        
        return res
                



