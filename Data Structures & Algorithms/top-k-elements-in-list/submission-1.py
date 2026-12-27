class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        dic = {}

        for a in nums:
            dic[a] = dic.get(a, 0) + 1

        return sorted(dic, key=dic.get, reverse=True)[:k]