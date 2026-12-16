"""
id: 155
title: Min Stack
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

class MinStack:

    def __init__(self):
        self.stack = []
        self.min_stack = []

    def push(self, value: int) -> None:
        self.stack.append(value)

        if not self.min_stack or value <= self.min_stack[-1]:
            self.min_stack.append(value)

    def pop(self) -> None:
        val = self.stack.pop()
        if val == self.min_stack[-1]:
            self.min_stack.pop()

    def top(self) -> int:
        if not self.isEmpty():
            return self.stack[-1]

    def getMin(self) -> int:
        if not self.isEmpty():
            return self.min_stack[-1]

    def isEmpty(self):
        return len(self.stack) == 0


if __name__ == '__main__':

    # Your MinStack object will be instantiated and called as such:
    # obj = MinStack()
    # obj.push(value)
    # obj.pop()
    # param_3 = obj.top()
    # param_4 = obj.getMin()

    # Your MinStack object will be instantiated and called as such:
    value = 5
    obj = MinStack()
    obj.push(value)
    obj.pop()
    param_3 = obj.top()
    param_4 = obj.getMin()


def test_examples():
    s = MinStack()
    s.push(-2); s.push(0); s.push(-3)
    assert s.getMin() == -3
    s.pop()
    assert s.top() == 0
    assert s.getMin() == -2
