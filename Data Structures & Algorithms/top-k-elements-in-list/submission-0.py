class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        dic = {}

        for a in nums:
            dic[a] = dic.get(a, 0) + 1

        result = []

        for i in range(k):
            temp = max(dic, key = dic.get)
            result.append(temp)
            dic.pop(temp)

        return result