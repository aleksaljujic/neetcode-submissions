
class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        maks = 0
        res_set = set(nums)

        for s in res_set:
            if s-1 in res_set:
                continue
            seq = 0
            temp = s
            while temp in res_set:
                seq+=1
                temp += 1
                
            maks = max(maks, seq)
        

        return maks




        