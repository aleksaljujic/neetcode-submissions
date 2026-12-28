class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        dic = {")":"(", "]":"[", "}":"{"}

        for b in s:
            if b in dic:
                if stack and dic[b] == stack[-1]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(b)

        return len(stack)==0

        