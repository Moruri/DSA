"""
LeetCode 1423: Maximum Points You Can Obtain from Cards
Difficulty: Medium
Topic: Sliding Window / Complement Window (take from both ends)

Problem
-------
Cards are laid out in a row with cardPoints[i] points each. In one step you
take a card from either the beginning or the end of the row. You must take
exactly k cards. Return the maximum total score.

Example:
  cardPoints = [1, 2, 3, 4, 5, 6, 1], k = 3  ->  12   (take the last three cards: 5 + 6 + 1)

Approach (thought process)
--------------------------
1. Brute force over every left/right choice sequence is 2^k - hopeless. But
   the ORDER of picks doesn't matter, only how many came from each end:
   any valid hand is "the first i cards + the last k - i cards" for some
   i in [0, k]. That is only k + 1 candidate hands.
2. Flip the picture: whatever you take, the cards you leave behind form ONE
   contiguous block of length n - k in the middle. Maximising what you take
   == minimising the sum of that middle block, because the total is fixed.
3. Equivalent sliding version (used below): start with the hand "first k
   cards". Then, k times, give back the rightmost card of the left part and
   take one more card from the right end. Each swap is O(1), so all k + 1
   hands are scored in O(k).

Why it works: every legal hand is a prefix + suffix totalling k cards, and
the slide enumerates exactly those k + 1 splits, updating the running sum
incrementally instead of recomputing it.

Complexity: O(k) time, O(1) extra space.
"""

from typing import List


class Solution:
    def maxScore(self, cardPoints: List[int], k: int) -> int:
        hand = sum(cardPoints[:k])  # i = k: all from the left
        best = hand
        n = len(cardPoints)
        for i in range(1, k + 1):
            # give back cardPoints[k - i] from the left, take cardPoints[n - i] from the right
            hand += cardPoints[n - i] - cardPoints[k - i]
            best = max(best, hand)
        return best

    def maxScore_middle_window(self, cardPoints: List[int], k: int) -> int:
        """Alternative: minimise the contiguous block of n - k cards left behind."""
        n = len(cardPoints)
        w = n - k
        total = sum(cardPoints)
        if w == 0:
            return total
        window = sum(cardPoints[:w])
        smallest = window
        for r in range(w, n):
            window += cardPoints[r] - cardPoints[r - w]
            smallest = min(smallest, window)
        return total - smallest


if __name__ == "__main__":
    s = Solution()
    cases = [
        ([1, 2, 3, 4, 5, 6, 1], 3, 12),
        ([2, 2, 2], 2, 4),
        ([9, 7, 7, 9, 7, 7, 9], 7, 55),
        ([1, 1000, 1], 1, 1),
        ([1, 79, 80, 1, 1, 1, 200, 1], 3, 202),
    ]
    for cards, k, want in cases:
        got = s.maxScore(cards, k)
        alt = s.maxScore_middle_window(cards, k)
        assert got == want == alt, (cards, k, got, alt, want)
        print(f"maxScore({cards}, k={k}) = {got}")
    print("All tests passed.")
