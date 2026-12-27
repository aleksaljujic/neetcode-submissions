class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        dic = {}

        for i,a in enumerate(nums):
            temp = target - a
            if temp in dic:
                return [dic[temp], i]
            dic[a] = i

        

        