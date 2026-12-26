import collections
class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:
        R,C = len(grid), len(grid[0])
        #Start at top left
        
        #(weight, x, y)
        heap = [(grid[0][0],0,0)]
        directions = [(1,0), (0,1), (-1,0), (0,-1)]
        seen = set()
        #Run djikstras (heap) where weight = grid[i][j]
        def _valid(r,c):
            if r < 0 or c < 0 or r >= R or c >= C:
                return False
            if (r,c) in seen:
                return False
            return True
        #Return the minimum time it takes to reach goal
        while heap:
            time, r, c = heapq.heappop(heap)

            if r == R - 1 and c == C - 1:
                return time
            if (r,c) in seen:
                continue
            
            seen.add((r,c))

            for dr, dc in directions:
                nr, nc = r + dr, c + dc
                
                if _valid(nr,nc):
                    weight = max(time, grid[nr][nc])
                    heapq.heappush(heap, (weight,nr,nc))
        
        return -1
        