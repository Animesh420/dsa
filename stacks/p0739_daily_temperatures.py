"""
id: 739
title: Daily Temperatures
difficulty: Medium
pattern: stacks
date: 2026-12-16
result: solved
hints: 0
minutes:
mistake:
reviews:
next_review: 2026-12-23
"""
# https://leetcode.com/problems/daily-temperatures/
from typing import List


class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        n = len(temperatures)
        ans = [0] * n
        stack = []

        for i in range(n):
            if i == 0:
                stack.append(i)
            else:
                while stack and temperatures[stack[-1]] < temperatures[i]:
                    pos = stack.pop()
                    ans[pos] = i - pos
                stack.append(i)

        return ans


def test_examples():
    s = Solution()
    assert s.dailyTemperatures([73, 74, 75, 71, 69, 72, 76, 73]) == [1, 1, 4, 2, 1, 1, 0, 0]
    assert s.dailyTemperatures([30, 40, 50, 60]) == [1, 1, 1, 0]
    assert s.dailyTemperatures([30, 60, 90]) == [1, 1, 0]
