class Solution:
    def minInterval(self, intervals: List[List[int]], queries: List[int]) -> List[int]:
        n = len(intervals)
        intervals.sort()
        ptr = 0

        smallest = []
        res = [-1] * len(queries)
        query = [(q,i) for i,q in enumerate(queries)]

        for q,i in sorted(query):
            while ptr < n and intervals[ptr][0] <= q:
                l,r = intervals[ptr]
                heapq.heappush(smallest, (r - l + 1, r))
                ptr += 1
            
            while smallest and smallest[0][1] < q:
                heapq.heappop(smallest)
            
            if smallest:
                res[i] = smallest[0][0]
        
        return res
        