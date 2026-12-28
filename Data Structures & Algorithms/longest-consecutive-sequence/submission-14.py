
class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums) == 0:
            return 0

        res = {n:None for n in nums}

        for n in nums:
            if n+1 in res.keys():
                res[n]=n+1

        val_set = set([v for v in res.values()])

        maks = 0
        seq = 0

        for k,v in res.items():
            temp = k
            seq = 0
            if temp in val_set:
                continue
            while(temp!=None):
                seq+=1
                temp = res[temp]
            
            maks = max(maks,seq)
        

        return maks




        