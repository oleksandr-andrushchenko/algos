# Given a positive integer n, generate an n x n matrix filled with elements from 1 to n2 in spiral order.

class Solution:
    def generateMatrix(self, n: int) -> list[list[int]]:
        matrix = [[0] * n for _ in range(n)]
        row = col = 0
        dr, dc = 0, 1

        for num in range(1, n * n + 1):
            matrix[row][col] = num

            if not (0 <= row + dr < n and
                    0 <= col + dc < n and
                    matrix[row + dr][col + dc] == 0):
                dr, dc = dc, -dr

            row += dr
            col += dc

        return matrix