"""
LeetCode 304: Range Sum Query 2D - Immutable
Difficulty: Medium
Topic: Matrix / 2D Prefix Sums (Inclusion-Exclusion)

Problem
-------
Given a 2D integer matrix, answer many queries sumRegion(r1, c1, r2, c2):
the sum of the rectangle with top-left (r1, c1) and bottom-right (r2, c2),
inclusive. The matrix never changes; sumRegion must run in O(1).

Example:
  matrix = [[3, 0, 1, 4, 2],
            [5, 6, 3, 2, 1],
            [1, 2, 0, 1, 5],
            [4, 1, 0, 1, 7],
            [1, 0, 3, 0, 5]]
  sumRegion(2, 1, 4, 3) -> 8   (2+0+1 + 1+0+1 + 0+3+0)

Approach (thought process)
--------------------------
1. Brute force adds up every cell in the rectangle: O(rows * cols) per
   query. With up to 10^4 queries that is far too slow, and it redoes the
   same additions again and again. Since the matrix is immutable, pay once
   up front and make each query cheap.
2. 1D warm-up (LeetCode 303 / 560): with prefix sums P[i] = sum(nums[:i]),
   any range sum is P[j+1] - P[i]. Lift the same idea to two dimensions.
3. Let P[r][c] = sum of the rectangle from (0, 0) to (r-1, c-1). The extra
   row and column of zeros (1-based padding) removes every edge-case "if".
   Build it with inclusion-exclusion:
       P[r+1][c+1] = matrix[r][c] + P[r][c+1] + P[r+1][c] - P[r][c]
   (the strip above + the strip to the left counts the top-left block twice,
   so subtract it once).
4. Query the rectangle (r1, c1)..(r2, c2) the same way in reverse: take the
   big block to the bottom-right corner, cut off the block above and the
   block to the left, then add back the top-left corner that was cut twice:
       P[r2+1][c2+1] - P[r1][c2+1] - P[r2+1][c1] + P[r1][c1]

Why it works: every cell inside the target rectangle is counted exactly
once by the first term and never removed. A cell above it is added once
and subtracted once. A cell left of it, the same. A cell in the top-left
corner is added once, subtracted twice, and added back once: net zero.

Complexity: O(rows * cols) time and space to build; O(1) per query.
"""


class NumMatrix:
    def __init__(self, matrix: list[list[int]]):
        rows = len(matrix)
        cols = len(matrix[0]) if rows else 0
        # P[r][c] = sum of matrix[0..r-1][0..c-1]; row 0 and column 0 are zeros
        self.P = [[0] * (cols + 1) for _ in range(rows + 1)]
        for r in range(rows):
            for c in range(cols):
                self.P[r + 1][c + 1] = (
                    matrix[r][c] + self.P[r][c + 1] + self.P[r + 1][c] - self.P[r][c]
                )

    def sumRegion(self, row1: int, col1: int, row2: int, col2: int) -> int:
        P = self.P
        return P[row2 + 1][col2 + 1] - P[row1][col2 + 1] - P[row2 + 1][col1] + P[row1][col1]


if __name__ == "__main__":
    m = [
        [3, 0, 1, 4, 2],
        [5, 6, 3, 2, 1],
        [1, 2, 0, 1, 5],
        [4, 1, 0, 1, 7],
        [1, 0, 3, 0, 5],
    ]
    nm = NumMatrix(m)
    assert nm.sumRegion(2, 1, 4, 3) == 8
    assert nm.sumRegion(1, 1, 2, 2) == 11
    assert nm.sumRegion(1, 2, 2, 4) == 12
    assert nm.sumRegion(0, 0, 0, 0) == 3
    assert nm.sumRegion(0, 0, 4, 4) == sum(map(sum, m))

    # brute-force cross-check on every rectangle
    import itertools
    R, C = len(m), len(m[0])
    for r1, r2 in itertools.combinations_with_replacement(range(R), 2):
        for c1, c2 in itertools.combinations_with_replacement(range(C), 2):
            brute = sum(m[r][c] for r in range(r1, r2 + 1) for c in range(c1, c2 + 1))
            assert nm.sumRegion(r1, c1, r2, c2) == brute
    print("304 all tests passed")
