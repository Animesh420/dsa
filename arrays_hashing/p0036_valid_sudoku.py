"""
id: 36
title: Valid Sudoku
difficulty: Medium
pattern: arrays_hashing
date: 2026-12-14
result: solved
hints: 0
minutes:
mistake:
reviews:
next_review: 2026-12-21
"""

from typing import List


class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:

        grid = board

        def validate_row_and_column(count):
            seen = set()
            for row in range(9):
                for elem in board[row][count]:
                    if elem == ".":
                        continue
                    if elem in seen:
                        return False
                    else:
                        seen.add(elem)

            seen = set()
            for col in range(9):
                for elem in board[count][col]:
                    if elem == ".":
                        continue
                    if elem in seen:
                        return False
                    else:
                        seen.add(elem)

            return True

        def validate_grid(start):

            q, r = divmod(start, 3)
            start_row = q * 3
            start_col = r * 3
            seen = set()

            for radius in range(2, -1, -1):
                print(start, start_row, start_col)
                elem = grid[start_row][start_col]
                if elem != "." and elem in seen:
                    return False
                else:
                    seen.add(elem)

                for r in range(radius, 0, -1):
                    if grid[start_row + r][start_col] != ".":
                        if grid[start_row + r][start_col] in seen:
                            return False
                        else:
                            seen.add(grid[start_row + r][start_col])

                    if grid[start_row][start_col + r] != ".":
                        if grid[start_row][start_col + r] in seen:
                            return False
                        else:
                            seen.add(grid[start_row][start_col + r])

                start_row += 1
                start_col += 1

            return True

        all_valid = [validate_grid(i) and validate_row_and_column(i) for i in range(9)]
        return all(all_valid)

if __name__ == '__main__':
    so = Solution()
    board = [["5","3",".",".","7",".",".",".","."]
            ,["6",".",".","1","9","5",".",".","."]
            ,[".","9","8",".",".",".",".","6","."]
            ,["8",".",".",".","6",".",".",".","3"]
            ,["4",".",".","8",".","3",".",".","1"]
            ,["7",".",".",".","2",".",".",".","6"]
            ,[".","6",".",".",".",".","2","8","."]
            ,[".",".",".","4","1","9",".",".","5"]
            ,[".",".",".",".","8",".",".","7","9"]]
    out = so.isValidSudoku(board)
    print(out)