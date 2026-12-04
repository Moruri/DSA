"""
LeetCode 1027: Longest Arithmetic Subsequence
Difficulty: Medium
Topic: Dynamic Programming / Hash Map per Index

Problem
-------
Given an integer array nums, return the length of the longest arithmetic
subsequence (elements in original order, consecutive differences equal).

Example:
  nums = [9, 4, 7, 2, 10]  ->  3   ([4, 7, 10], difference 3)
  nums = [20, 1, 15, 3, 10, 5, 8]  ->  4   ([20, 15, 10, 5], difference -5)

Approach (thought process)
--------------------------
1. A subsequence is defined by its last element and its common
   difference. If I know the best chain ending at j with difference d,
   then nums[i] (i > j) extends it exactly when nums[i] - nums[j] == d.
2. So the state is dp[i][d] = length of the longest arithmetic
   subsequence ending at index i with difference d. Differences can be
   negative and sparse, so store a dict per index instead of a 2D array.
3. Transition: for every pair j < i, let d = nums[i] - nums[j]:
       dp[i][d] = dp[j].get(d, 1) + 1
   (default 1 means "nums[j] alone", so a fresh pair gives length 2).
4. Answer is the max value seen. Any array of length >= 2 has answer
   at least 2, since any two elements form an arithmetic pair.

Why it works: every arithmetic subsequence ending at i has a unique
second-to-last element j and difference d, and its prefix up to j is
itself an arithmetic subsequence with difference d - so the best one is
captured by dp[j][d] + 1. Same "extend the best chain ending earlier"
idea as LIS (300), but keyed by the step size too.

Complexity: O(n^2) time, O(n^2) space in the worst case (one dict entry
per pair).
"""


class Solution:
    def longestArithSeqLength(self, nums: list[int]) -> int:
        dp: list[dict[int, int]] = [{} for _ in nums]
        best = 2 if len(nums) >= 2 else len(nums)
        for i in range(len(nums)):
            for j in range(i):
                d = nums[i] - nums[j]
                length = dp[j].get(d, 1) + 1
                if length > dp[i].get(d, 0):
                    dp[i][d] = length
                    if length > best:
                        best = length
        return best


if __name__ == "__main__":
    s = Solution()
    assert s.longestArithSeqLength([3, 6, 9, 12]) == 4
    assert s.longestArithSeqLength([9, 4, 7, 2, 10]) == 3
    assert s.longestArithSeqLength([20, 1, 15, 3, 10, 5, 8]) == 4
    assert s.longestArithSeqLength([5, 5, 5, 5]) == 4
    assert s.longestArithSeqLength([1, 2]) == 2
    print("1027 all tests passed")
