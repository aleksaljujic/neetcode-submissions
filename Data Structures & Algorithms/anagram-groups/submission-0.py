class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        if len(strs) <= 1:
            return [strs]
        
        dic = {}

        for s in strs:
            key = str(sorted(s))
            if key not in dic:
                dic[key] = []
            dic[key].append(s)
        
        return [v for _,v in dic.items()]

            