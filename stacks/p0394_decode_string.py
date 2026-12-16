"""
id: 394
title: Decode String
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
    def decodeString(self, s: str) -> str:

        stack = []

        i = 0
        n = len(s)

        while i < n:
            letter = s[i]
            if letter == ']':

                char, nums = [], []
                while stack and stack[-1].isalpha():
                    char.append(stack.pop())

                prefix = ''.join(char[::-1])

                if stack[-1] == '[':
                    stack.pop()

                while stack and stack[-1].isdigit():
                    nums.append(stack.pop())

                num = int(''.join(nums[::-1]))
                stack.append(prefix * num)
            else:
                stack.append(letter)
            i += 1

        return "".join(stack)


def test_examples():
    s = Solution()
    assert s.decodeString("3[a]2[bc]") == "aaabcbc"
    assert s.decodeString("3[a2[c]]") == "accaccacc"
    assert s.decodeString("2[abc]3[cd]ef") == "abcabccdcdcdef"
    assert s.decodeString("10[a]") == "a" * 10
