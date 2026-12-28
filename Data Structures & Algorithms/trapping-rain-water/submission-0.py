class Solution:
    def trap(self, height: List[int]) -> int:
        prefix = []
        postfix = []
        res = []

        max_l = 0

        for h in height:
            max_l = max(max_l, h)
            prefix.append(max_l)

        max_r = 0

        for h in reversed(height):
            max_r = max(max_r, h)
            postfix.append(max_r)

        postfix.reverse()

        for i in range(len(height)):
            res.append(max(0, min(prefix[i], postfix[i]) - height[i]))

        return sum(res)