"""LeetCode 34 - Find First and Last Position of Element in Sorted Array (Medium)

Thought process:
1. A plain binary search finds *some* index of target, but duplicates form a
   contiguous block and we need both of its edges in O(log n).
2. Reframe as two boundary searches. lower_bound(x) = first index i with
   nums[i] >= x. The block of target starts at lower_bound(target) and ends
   just before lower_bound(target + 1).
3. lower_bound keeps a half-open window [lo, hi): if nums[mid] < x the answer
   is strictly right of mid (lo = mid + 1), otherwise mid itself might be the
   answer so we keep it (hi = mid). The window shrinks every step and stops
   when lo == hi -- that single point is the boundary.
4. Why it works: the predicate "nums[i] >= x" is False...False True...True on
   a sorted array, and binary search finds the first True of any monotone
   predicate. Reusing one helper for both edges avoids off-by-one variants.
5. If the start is out of range or nums[start] != target, target is absent.

Complexity: O(log n) time (two binary searches), O(1) space.
"""
from typing import List


def lower_bound(nums: List[int], x: int) -> int:
    lo, hi = 0, len(nums)
    while lo < hi:
        mid = (lo + hi) // 2
        if nums[mid] < x:
            lo = mid + 1
        else:
            hi = mid
    return lo


def search_range(nums: List[int], target: int) -> List[int]:
    start = lower_bound(nums, target)
    if start == len(nums) or nums[start] != target:
        return [-1, -1]
    return [start, lower_bound(nums, target + 1) - 1]


if __name__ == "__main__":
    assert search_range([5, 7, 7, 8, 8, 10], 8) == [3, 4]
    assert search_range([5, 7, 7, 8, 8, 10], 6) == [-1, -1]
    assert search_range([], 0) == [-1, -1]
    assert search_range([2, 2, 2, 2], 2) == [0, 3]
    assert search_range([1], 1) == [0, 0]
    assert search_range([1, 3], 4) == [-1, -1]
    print(search_range([5, 7, 7, 8, 8, 10], 8))
    print("All Find First and Last Position tests passed.")
