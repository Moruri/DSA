"""
LeetCode 1202: Smallest String With Swaps
Difficulty: Medium
Topic: Union-Find / Graph Components + Sorting

Problem
-------
Given a string s and a list of index pairs [a, b], you may swap the characters
at any pair any number of times. Return the lexicographically smallest string
you can reach.

Example 1:
  Input:  s = "dcab", pairs = [[0,3],[1,2]]
  Output: "bacd"
Example 2:
  Input:  s = "dcab", pairs = [[0,3],[1,2],[0,2]]
  Output: "abcd"
Example 3:
  Input:  s = "cba", pairs = [[0,1],[1,2]]
  Output: "abc"

Approach (thought process)
--------------------------
1. Think of indices as nodes and pairs as edges. Swaps chain: if 0<->1 and
   1<->2 are allowed, then 0 and 2 can trade too (route through 1). With
   unlimited swaps, adjacent transpositions generate every permutation, so
   the characters inside one connected component can be arranged in ANY order.
2. Characters can never cross between components, so each component is an
   independent sub-problem.
3. Lexicographically smallest means: in each component, put the smallest
   characters at the smallest indices. Sort the component's indices and its
   characters, then zip them back together.
4. Union-Find is the natural tool for building components from an edge list:
   union each pair, then group indices by their root.

Complexity: O(n log n + m * alpha(n)) time (sorting within groups dominates),
O(n) space, where n = len(s) and m = len(pairs).
"""

from __future__ import annotations

from collections import defaultdict
from typing import List


class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: List[List[int]]) -> str:
        n = len(s)
        parent = list(range(n))
        size = [1] * n

        def find(x: int) -> int:
            while parent[x] != x:
                parent[x] = parent[parent[x]]  # path halving
                x = parent[x]
            return x

        def union(a: int, b: int) -> None:
            ra, rb = find(a), find(b)
            if ra == rb:
                return
            if size[ra] < size[rb]:
                ra, rb = rb, ra
            parent[rb] = ra
            size[ra] += size[rb]

        for a, b in pairs:
            union(a, b)

        groups: defaultdict[int, List[int]] = defaultdict(list)
        for i in range(n):  # indices are appended in increasing order
            groups[find(i)].append(i)

        out = list(s)
        for idxs in groups.values():
            chars = sorted(s[i] for i in idxs)
            for i, ch in zip(idxs, chars):
                out[i] = ch
        return "".join(out)


if __name__ == "__main__":
    sol = Solution()
    cases = [
        ("dcab", [[0, 3], [1, 2]], "bacd"),
        ("dcab", [[0, 3], [1, 2], [0, 2]], "abcd"),
        ("cba", [[0, 1], [1, 2]], "abc"),
        ("zxy", [], "zxy"),
        ("udyyek", [[3, 3], [3, 0], [5, 1], [3, 1], [3, 4], [3, 5]], "deykuy"),
    ]
    for s, pairs, expected in cases:
        got = sol.smallestStringWithSwaps(s, pairs)
        assert got == expected, (s, pairs, got, expected)
        print(f"smallestStringWithSwaps({s!r}, {pairs}) = {got!r}")
    print("All tests passed.")
