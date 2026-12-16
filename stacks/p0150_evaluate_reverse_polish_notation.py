"""
id: 150
title: Evaluate Reverse Polish Notation
difficulty: Medium
pattern: stacks
date: 2026-12-14
result: solved
hints: 0
minutes:
mistake:
reviews:
next_review: 2026-12-21
"""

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


def test_examples():
    s = Solution()
    assert s.evalRPN(["2", "1", "+", "3", "*"]) == 9
    assert s.evalRPN(["4", "13", "5", "/", "+"]) == 6
    assert s.evalRPN(["10", "6", "9", "3", "+", "-11", "*", "/", "*", "17", "+", "5", "+"]) == 22
