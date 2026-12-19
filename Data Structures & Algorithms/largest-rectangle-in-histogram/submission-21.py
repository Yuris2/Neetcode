class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        n = len(heights)
        stack = []
        res = 0
        
        for i,h in enumerate(heights):
            backfill = i

            while stack and stack[-1][1] > h:
                index, height = stack.pop()
                res = max(res, (i - index) * height)
                backfill = index
            
            stack.append((backfill, h))
        
        while stack:
            index, height = stack.pop()
            res = max(res, (n - index) * height)
        
        return res


        