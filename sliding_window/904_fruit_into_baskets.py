"""
LeetCode 904: Fruit Into Baskets
Difficulty: Medium
Topic: Sliding Window / Hash Map

Problem
-------
fruits[i] is the type of fruit on tree i in a row. You have two baskets, each
holding only one fruit type (unlimited amount). Starting at any tree, you pick
one fruit from every tree moving right, and must stop when a tree's fruit fits
no basket. Return the maximum number of fruits you can pick.

Example 1:
  Input:  fruits = [1,2,1]
  Output: 3
Example 2:
  Input:  fruits = [0,1,2,2]
  Output: 3   (pick [1,2,2])
Example 3:
  Input:  fruits = [1,2,3,2,2]
  Output: 4   (pick [2,3,2,2])

Approach (thought process)
--------------------------
1. Strip the story away: find the longest contiguous subarray containing at
   most 2 distinct values. "Longest contiguous run satisfying a condition that
   only gets worse as it grows" is the classic variable-size sliding window.
2. Grow the window with the right pointer, counting each type in a dict.
3. When the dict holds 3 types, the window is invalid. Shrink from the left,
   decrementing counts and deleting a type when it hits 0, until only 2 remain.
4. After each step the window is valid, so record its length.
5. Why it works: if window [l, r] is invalid, any window [l', r] with l' < l
   is also invalid (it contains at least as many types), so the left pointer
   never needs to move back. Each index enters and leaves at most once.

Complexity: O(n) time, O(1) extra space (dict holds at most 3 keys).
"""

from __future__ import annotations

from collections import defaultdict
from typing import List


class Solution:
    def totalFruit(self, fruits: List[int]) -> int:
        count: defaultdict[int, int] = defaultdict(int)
        left = best = 0
        for right, fruit in enumerate(fruits):
            count[fruit] += 1
            while len(count) > 2:
                gone = fruits[left]
                count[gone] -= 1
                if count[gone] == 0:
                    del count[gone]
                left += 1
            best = max(best, right - left + 1)
        return best


if __name__ == "__main__":
    s = Solution()
    cases = [
        ([1, 2, 1], 3),
        ([0, 1, 2, 2], 3),
        ([1, 2, 3, 2, 2], 4),
        ([3, 3, 3, 1, 2, 1, 1, 2, 3, 3, 4], 5),
        ([7], 1),
    ]
    for fruits, expected in cases:
        got = s.totalFruit(fruits)
        assert got == expected, (fruits, got, expected)
        print(f"totalFruit({fruits}) = {got}")
    print("All tests passed.")
