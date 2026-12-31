class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        operations = {"+", "-", "*", "/"}
        for i, n in enumerate(tokens):
            if n in operations:
                a = int(stack.pop())
                b = int(stack.pop())
                if n == "+":
                    stack.append(b + a)
                elif n == "-":
                    stack.append(b - a)
                elif n == "*":
                    stack.append(b * a)
                elif n == "/":
                    stack.append(int(b / a))
            else:
                stack.append(n)
        return int(stack[0])
