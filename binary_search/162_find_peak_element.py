"""
LeetCode 162: Find Peak Element
Difficulty: Medium
Topic: Binary Search / Slope Following

Problem
-------
A peak element is strictly greater than its neighbours. Given nums where
nums[i] != nums[i + 1], return the index of ANY peak. Imagine
nums[-1] = nums[n] = -infinity. Must run in O(log n).

Examples:
  [1, 2, 3, 1]          -> 2
  [1, 2, 1, 3, 5, 6, 4] -> 1 or 5

Approach (thought process)
--------------------------
1. Binary search usually needs a sorted array, but it really only needs a
   rule that tells us which half is guaranteed to contain an answer.
2. Look at mid and mid + 1. If nums[mid] < nums[mid + 1] we are on an
   uphill slope going right. Keep walking right and either the values keep
   rising until the end (the last element is a peak, since nums[n] = -inf)
   or they eventually drop (the top just before the drop is a peak).
   Either way a peak exists in (mid, hi], so lo = mid + 1.
3. Otherwise nums[mid] > nums[mid + 1]: we are going downhill to the
   right, so by the mirror argument a peak exists in [lo, mid] (mid itself
   might be it), so hi = mid.
4. The window always contains a peak and shrinks every step; when lo == hi
   that single index is the peak.

Why it works: the invariant "[lo, hi] contains a peak" holds at the start
(the whole array, thanks to the -inf borders) and each step keeps the half
the slope points toward, which provably still holds a peak.

Complexity: O(log n) time, O(1) space.
"""

from typing import List


class Solution:
    def findPeakElement(self, nums: List[int]) -> int:
        lo, hi = 0, len(nums) - 1
        while lo < hi:
            mid = (lo + hi) // 2
            if nums[mid] < nums[mid + 1]:
                lo = mid + 1  # uphill to the right: a peak lies beyond mid
            else:
                hi = mid      # downhill: mid or something left of it is a peak
        return lo


def is_peak(nums: List[int], i: int) -> bool:
    left = nums[i - 1] if i > 0 else float("-inf")
    right = nums[i + 1] if i + 1 < len(nums) else float("-inf")
    return left < nums[i] > right


if __name__ == "__main__":
    s = Solution()
    assert s.findPeakElement([1, 2, 3, 1]) == 2
    assert s.findPeakElement([1, 2, 1, 3, 5, 6, 4]) in (1, 5)
    assert s.findPeakElement([7]) == 0
    assert s.findPeakElement([1, 2]) == 1
    assert s.findPeakElement([2, 1]) == 0
    for arr in ([5, 4, 3, 2, 1], [1, 3, 2, 4, 3, 5, 4], [1, 2, 3, 4, 5]):
        i = s.findPeakElement(arr)
        assert is_peak(arr, i)
        print(arr, "-> peak at index", i, "value", arr[i])
    print("All tests passed.")
