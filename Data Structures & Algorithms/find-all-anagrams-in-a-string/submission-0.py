from collections import Counter, defaultdict
from typing import List

class Solution:
    def findAnagrams(self, s: str, p: str) -> List[int]:
        if len(s) < len(p):
            return []
        
        res = []
        countP = Counter(p)
        countS = defaultdict(int)
        l, r = 0, 0

        # Build the initial window of size len(p)
        while r < len(p):
            countS[s[r]] += 1
            r += 1
            
        if countS == countP:
            res.append(l)

        while r < len(s):
            # Remove left char and clean up zero-count key
            countS[s[l]] -= 1
            if countS[s[l]] == 0:
                del countS[s[l]]
            l += 1

            # Add current right char, then advance r
            countS[s[r]] += 1
            r += 1

            if countS == countP:
                res.append(l)
        
        return res