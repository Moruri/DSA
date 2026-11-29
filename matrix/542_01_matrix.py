"""LeetCode 542 - 01 Matrix (Medium)

Thought process:
1. Naive: BFS from every 1 to its nearest 0 -> O((mn)^2). Too slow.
2. Flip the direction: every 0 is already at distance 0. Start ONE BFS with
   all zeros in the queue at once (multi-source BFS). The wave ripples outward
   one layer per step, so the first time it reaches a cell is via the nearest 0.
3. Mark 1-cells as "unvisited" (-1). When we pop (r, c) and see an unvisited
   neighbour, its distance is dist[r][c] + 1 -- set it and enqueue it. Each
   cell is assigned exactly once, and BFS order guarantees it is minimal.
4. Why it works: think of a super-source node linked to every 0 with weight 0;
   multi-source BFS is ordinary BFS from that super-source on an unweighted grid.

Complexity: O(m*n) time (each cell enqueued once), O(m*n) space for the queue.
(Alternative: two DP passes -- top-left then bottom-right -- also O(m*n).)
"""
from collections import deque
from typing import List


def update_matrix(mat: List[List[int]]) -> List[List[int]]:
    rows, cols = len(mat), len(mat[0])
    dist = [[0 if mat[r][c] == 0 else -1 for c in range(cols)] for r in range(rows)]
    queue = deque((r, c) for r in range(rows) for c in range(cols) if mat[r][c] == 0)

    while queue:
        r, c = queue.popleft()
        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and dist[nr][nc] == -1:
                dist[nr][nc] = dist[r][c] + 1
                queue.append((nr, nc))
    return dist


if __name__ == "__main__":
    assert update_matrix([[0, 0, 0], [0, 1, 0], [0, 0, 0]]) == [[0, 0, 0], [0, 1, 0], [0, 0, 0]]
    assert update_matrix([[0, 0, 0], [0, 1, 0], [1, 1, 1]]) == [[0, 0, 0], [0, 1, 0], [1, 2, 1]]
    assert update_matrix([[0, 1, 1, 1]]) == [[0, 1, 2, 3]]
    assert update_matrix([[1, 1], [1, 0]]) == [[2, 1], [1, 0]]
    print(update_matrix([[0, 0, 0], [0, 1, 0], [1, 1, 1]]))
    print("All 01 Matrix tests passed.")
