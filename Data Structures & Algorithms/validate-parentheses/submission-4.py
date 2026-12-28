class Solution:
    def isValid(self, s: str) -> bool:
        stack = []

        for b in s:
            if b in ["(","[","{"]:
                stack.append(b)
            else:
                if stack and (b==")" and stack[-1] == "(" or b=="]" and stack[-1] == "[" or b=="}" and stack[-1] == "{"):
                    stack.pop()
                else:
                    return False

        return len(stack)==0

        