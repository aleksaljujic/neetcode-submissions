class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        res = []
        nums = sorted(nums)

        i=0
        j=len(nums)-1

        for i in range(len(nums)):
            k=i+1
            temp = len(nums)-1
            if i-1>=0 and nums[i]==nums[i-1]:
                i+=1
                continue
            while k<temp:
                if nums[i]+nums[k]+nums[temp]==0:
                    res.append([nums[i],nums[k],nums[temp]])
                    while temp-1>k and nums[temp] == nums[temp-1]:
                        temp-=1
                    temp-=1
                elif nums[i]+nums[k]+nums[temp]<0:
                    k+=1
                else:
                    temp-=1

        return res


            