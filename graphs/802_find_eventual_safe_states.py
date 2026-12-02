"""
LeetCode 802: Find Eventual Safe States
Difficulty: Medium
Topic: Graphs / Reverse Topological Sort (Kahn on out-degrees)

Problem
-------
A directed graph has n nodes; graph[i] lists the nodes i points to. A
terminal node has no outgoing edges. A node is SAFE if every path starting
from it ends at a terminal node (i.e. no path from it can reach a cycle).
Return all safe nodes in ascending order.

Example:
  graph = [[1,2],[2,3],[5],[0],[5],[],[]]  ->  [2, 4, 5, 6]

Approach (thought process)
--------------------------
1. Terminal nodes are safe by definition. A node is safe exactly when ALL of
   its out-neighbours are safe. That is a "peel from the sinks" condition -
   the mirror image of Kahn's algorithm, which peels from the sources.
2. So reverse every edge and track each node's ORIGINAL out-degree. Start a
   queue with all out-degree-0 nodes (terminals). When a node is confirmed
   safe, walk its reversed edges to its predecessors and decrement their
   out-degree; a predecessor whose count hits 0 now has only safe children,
   so it is safe too.
3. Nodes on a cycle (or that can reach one) never get their count to 0,
   because the cycle edges are never peeled. They stay unsafe automatically.

Alternative: 3-colour DFS (white/grey/black). Hitting a grey node means a
cycle; a node is safe if its DFS finishes without touching a cycle. Same
complexity, but the Kahn version avoids recursion depth issues.

Why it works: by induction on peel order, every popped node has all
out-neighbours already proven safe; conversely, a node with a path to a
cycle always keeps at least one un-peeled out-edge.

Complexity: O(V + E) time and space.
"""

from collections import deque
from typing import List


class Solution:
    def eventualSafeNodes(self, graph: List[List[int]]) -> List[int]:
        n = len(graph)
        reverse = [[] for _ in range(n)]
        outdeg = [0] * n
        for u, nbrs in enumerate(graph):
            outdeg[u] = len(nbrs)
            for v in nbrs:
                reverse[v].append(u)

        queue = deque(u for u in range(n) if outdeg[u] == 0)
        safe = [False] * n
        while queue:
            v = queue.popleft()
            safe[v] = True
            for u in reverse[v]:
                outdeg[u] -= 1
                if outdeg[u] == 0:
                    queue.append(u)

        return [u for u in range(n) if safe[u]]


if __name__ == "__main__":
    s = Solution()
    cases = [
        ([[1, 2], [2, 3], [5], [0], [5], [], []], [2, 4, 5, 6]),
        ([[1, 2, 3, 4], [1, 2], [3, 4], [0, 4], []], [4]),
        ([[]], [0]),
        ([[0]], []),
        ([[1], [2], []], [0, 1, 2]),
    ]
    for g, want in cases:
        got = s.eventualSafeNodes(g)
        assert got == want, (g, got, want)
        print(f"eventualSafeNodes({g}) = {got}")
    print("All tests passed.")
