"""
id: 1209
title: Remove All Adjacent Duplicates in String II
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

class Solution:
    def removeDuplicates(self, s: str, k: int) -> str:

        stack_mismatch = []
        stack_all = list(s)

        while stack_all:
            count = {}
            while stack_all:
                p = stack_all.pop(0)
                count[p] = count.get(p, 0) + 1
                if count[p] == k:
                    while stack_mismatch and stack_mismatch[-1] == p:
                        stack_mismatch.pop()
                    stack_all = stack_mismatch + stack_all
                    stack_mismatch = []
                    count = {}
                else:
                    stack_mismatch.append(p)

        return "".join(stack_mismatch)


if __name__ == '__main__':
    so = Solution()
    s = "yfttttfbbbbnnnnffbgffffgbbbbgssssgthyyyy"
    k = 4
    out = so.removeDuplicates(s, k)
    print(out)


def test_examples():
    s = Solution()
    assert s.removeDuplicates("abcd", 2) == "abcd"
    assert s.removeDuplicates("deeedbbcccbdaa", 3) == "aa"
    assert s.removeDuplicates("pbbcggttciiippooaais", 2) == "ps"
