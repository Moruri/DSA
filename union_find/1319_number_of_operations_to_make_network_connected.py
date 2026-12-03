"""
LeetCode 1319: Number of Operations to Make Network Connected
Difficulty: Medium
Topic: Union-Find / Counting Components

Problem
-------
n computers (0..n-1) are joined by cables connections[i] = [a, b]. In one
operation you may unplug any existing cable and plug it between any two
computers. Return the minimum number of operations to connect every
computer, or -1 if it is impossible.

Example:
  n = 4, connections = [[0,1],[0,2],[1,2]]  ->  1
  (cable 1-2 is redundant; move it to join computer 3)

Approach (thought process)
--------------------------
1. Feasibility first: a connected graph on n nodes needs at least n - 1
   edges. If len(connections) < n - 1, no amount of rewiring helps -> -1.
2. Otherwise we always have enough cables. Think in components: if the
   network currently splits into c connected components, we need exactly
   c - 1 new links to stitch them into one, and each operation adds one
   link. So the answer is c - 1.
3. Where do the spare cables come from? Every edge that joins two nodes
   already in the same component is redundant (it closes a cycle). With
   E >= n - 1 edges and c components, the number of redundant edges is
   E - (n - c) >= c - 1, so there are always enough to move.
4. Counting components is a textbook Union-Find job: start with n sets,
   and every successful union (two different roots) merges two components,
   so components = n - successful_unions.

Why it works: c - 1 is a lower bound (each operation can reduce the
component count by at most one) and it is achievable by step 3.

Complexity: O(n + E * alpha(n)) time with path compression + union by
size, O(n) space.
"""

from typing import List


class Solution:
    def makeConnected(self, n: int, connections: List[List[int]]) -> int:
        if len(connections) < n - 1:
            return -1

        parent = list(range(n))
        size = [1] * n

        def find(x: int) -> int:
            while parent[x] != x:
                parent[x] = parent[parent[x]]  # path halving
                x = parent[x]
            return x

        components = n
        for a, b in connections:
            ra, rb = find(a), find(b)
            if ra == rb:
                continue  # redundant cable - a spare we can move later
            if size[ra] < size[rb]:
                ra, rb = rb, ra
            parent[rb] = ra
            size[ra] += size[rb]
            components -= 1

        return components - 1


if __name__ == "__main__":
    s = Solution()
    assert s.makeConnected(4, [[0, 1], [0, 2], [1, 2]]) == 1
    assert s.makeConnected(6, [[0, 1], [0, 2], [0, 3], [1, 2], [1, 3]]) == 2
    assert s.makeConnected(6, [[0, 1], [0, 2], [0, 3], [1, 2]]) == -1
    assert s.makeConnected(1, []) == 0
    assert s.makeConnected(3, [[0, 1], [1, 2]]) == 0
    print("1319 all tests passed")
