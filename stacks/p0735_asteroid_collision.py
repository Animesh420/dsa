"""
id: 735
title: Asteroid Collision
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

class Solution:
    def asteroidCollision(self, asteroids: list[int]) -> list[int]:

        stack = []


        for ast in asteroids:
            destroyed = False

            while stack and stack[-1] > 0 and ast < 0:
                if abs(stack[-1]) < abs(ast):
                    stack.pop()
                    continue
                elif abs(stack[-1]) == abs(ast):
                    stack.pop()
                    destroyed = True
                    break
                else:
                    destroyed = True
                    break

            if not destroyed:
                stack.append(ast)

        return stack

if __name__ == '__main__':
    so = Solution()
    out = so.asteroidCollision(asteroids = [3,5,-6,2,-1,4])
    print(out)


def test_examples():
    s = Solution()
    assert s.asteroidCollision([5, 10, -5]) == [5, 10]
    assert s.asteroidCollision([8, -8]) == []
    assert s.asteroidCollision([10, 2, -5]) == [10]
