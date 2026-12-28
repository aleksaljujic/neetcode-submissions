class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        dic = {")":"(", "]":"[", "}":"{"}

        for b in s:
            if b in dic.values():
                stack.append(b)
            else:
                if stack and dic[b] == stack[-1]:
                    stack.pop()
                else:
                    return False

        return len(stack)==0

        