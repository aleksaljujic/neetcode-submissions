class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        d1 = {}

        for i in s:
            d1[i] = d1.get(i, 0) + 1
        
        for i in t:
            if d1.get(i, 0) == 0:
                return False
            d1[i] -= 1
        
        return True