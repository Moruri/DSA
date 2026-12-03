"""
LeetCode 90: Subsets II
Difficulty: Medium
Topic: Backtracking / Duplicate Skipping

Problem
-------
Given an integer array nums that may contain duplicates, return all
possible subsets (the power set) without duplicate subsets. Any order.

Example:
  nums = [1,2,2]  ->  [[], [1], [1,2], [1,2,2], [2], [2,2]]

Approach (thought process)
--------------------------
1. Without duplicates (LeetCode 78) the classic backtracking is: at depth
   'start', every index i >= start may be the NEXT element appended; record
   the current path at every node of the recursion tree.
2. Duplicates create identical branches: for [1,2,2], choosing the first 2
   or the second 2 as "the next element" leads to the same subsets.
3. Fix: sort nums so equal values sit together. Then, inside one level of
   the loop, skip nums[i] if i > start and nums[i] == nums[i-1]. That means
   "among equal values, only the first one may start a branch at this
   level". Deeper levels can still take the next copy, which is how [2,2]
   gets built - we only forbid picking a later copy as a SIBLING.
4. Each unique subset is therefore generated exactly once, in the
   canonical form "use the first m copies of each value".

Why it works: a subset of a multiset is determined by how many copies of
each value it holds. Sorting + sibling-skip forces every subset to be
built from the leftmost copies, so each count vector maps to one path.

Complexity: O(n * 2^n) time in the worst case (all distinct), O(n)
recursion depth plus output size.
"""

from typing import List


class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        result: List[List[int]] = []
        path: List[int] = []

        def backtrack(start: int) -> None:
            result.append(path[:])
            for i in range(start, len(nums)):
                if i > start and nums[i] == nums[i - 1]:
                    continue  # same value as previous sibling -> same subtree
                path.append(nums[i])
                backtrack(i + 1)
                path.pop()

        backtrack(0)
        return result


if __name__ == "__main__":
    s = Solution()

    def norm(xs):
        return sorted(tuple(x) for x in xs)

    assert norm(s.subsetsWithDup([1, 2, 2])) == norm(
        [[], [1], [1, 2], [1, 2, 2], [2], [2, 2]]
    )
    assert norm(s.subsetsWithDup([0])) == norm([[], [0]])
    out = s.subsetsWithDup([4, 4, 4, 1, 4])
    assert len(out) == len(set(map(tuple, out))) == 10  # (1 or not) x (0..4 fours)
    print("90 all tests passed")
