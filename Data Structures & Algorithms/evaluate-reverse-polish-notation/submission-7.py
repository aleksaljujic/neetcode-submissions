class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []

        for t in tokens:
            if t in {"+", "-", "*", "/"}:
                if stack: 
                    b = stack.pop()
                if stack:
                    a = stack.pop()
                if a!=None and b!=None:
                    match t:
                        case "+":
                            stack.append(a+b)
                        case "-":
                            stack.append(a-b)
                        case "/":
                            stack.append(int(a/b))
                        case "*":
                            stack.append(a*b)
            else:
                stack.append(int(t))
        return stack[-1]