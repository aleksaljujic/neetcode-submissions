class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        res = []
        nums = sorted(nums)

        i=0
        j=len(nums)-1

        while(i<j):
            k=i+1
            temp = j
            while(k<temp):
                if nums[i]+nums[k]+nums[temp]==0:
                    if [nums[i],nums[k],nums[temp]] not in res:
                        res.append([nums[i],nums[k],nums[temp]])
                    temp -=1
                elif nums[i]+nums[k]+nums[temp]<0:
                    k+=1
                else:
                    temp-=1
            i+=1

        return res


            