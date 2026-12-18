class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        operations = {"+", "-", "*", "/"}
        stack = []
        for i, n in enumerate(tokens):
            if n in operations:
                a = int(stack.pop())
                b = int(stack.pop())
                if n == "+":
                    res = b + a
                elif n == "-":
                    res = b - a
                elif n == "*":
                    res = b * a
                elif n == "/":
                    res = int(b / a)
                stack.append(res)
            else:
                stack.append(int(n))
        return stack[0]