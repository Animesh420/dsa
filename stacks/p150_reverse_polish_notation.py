# Problem
# https://leetcode.com/problems/evaluate-reverse-polish-notation/


class Solution:
    def evalRPN(self, tokens: list[str]) -> int:

        def divide(a, b):
            q = abs(a) // abs(b)
            if (a < 0) ^ (b < 0):
                q = -q
            return q

        operators = {
            "+": lambda x, y: x + y,
            "-": lambda x, y: x - y,
            "*": lambda x, y: x * y,
            "/": divide
        }

        stack = []
        for elem in tokens:
            if elem in operators:
                second = stack.pop()
                first = stack.pop()

                result = operators[elem](first, second)
                stack.append(result)
            else:
                stack.append(int(elem))

        return stack.pop()


if __name__ == '__main__':
    so = Solution()
    tokens = ["10","6","9","3","+","-11","*","/","*","17","+","5","+"]
    out = so.evalRPN(tokens)
    print(out)