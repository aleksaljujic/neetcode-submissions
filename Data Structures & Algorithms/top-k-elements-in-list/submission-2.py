class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        dic = {}
        for n in nums:
            dic[n] = dic.get(n,0) + 1

        buckets = [[] for i in range(len(nums)+1)]
        for key,v in dic.items():
            buckets[v].append(key)

        result = []
        c = 0
        for i in range(len(buckets) - 1, 0, -1):
            if len(buckets[i]) != 0:
                for j in buckets[i]:
                    if c == k:
                        break
                    result.append(j)
                    c += 1
        return result

            



