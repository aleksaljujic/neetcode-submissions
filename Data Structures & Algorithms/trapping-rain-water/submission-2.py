class Solution:
    def trap(self, height: List[int]) -> int:
        prefix = []
        postfix = []

        max_l = 0
        max_r = 0
        vol = 0

        i=0
        j=len(height)-1

        while i<j:
            max_l = max(max_l, height[i])
            max_r = max(max_r, height[j])

            vol += max_l - height[i] + max_r - height[j]

            if height[j] > height[i]:
                i+=1
            else:
                j-=1

        return vol


