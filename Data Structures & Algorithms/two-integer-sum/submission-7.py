class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        dic = {}

        for i in range(len(nums)):
            dic[nums[i]] = i

        for j in range(len(nums)):
            temp = target - nums[j]
            if temp in dic and j != dic[temp]:
                return [j, dic[temp]]

        

        