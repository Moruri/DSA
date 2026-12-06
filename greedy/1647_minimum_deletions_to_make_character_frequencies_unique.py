"""
LeetCode 1647: Minimum Deletions to Make Character Frequencies Unique
Difficulty: Medium
Topic: Greedy / Frequency Counting

Problem
-------
A string is "good" if no two different characters have the same frequency.
Return the minimum number of characters to delete from s to make it good.
(A character deleted down to 0 occurrences no longer counts.)

Examples:
  "aab"      -> 0   (a:2, b:1 already distinct)
  "aaabbbcc" -> 2   (a:3, b:3, c:2 -> delete 2 b's -> 3, 1, 2)
  "ceabaacb" -> 2   (a:3, c:2, b:2, e:1 -> 3, 2, 1, 0)

Approach (thought process)
--------------------------
1. Only the counts matter, not which letters they belong to. Count once,
   then think about a multiset of at most 26 numbers.
2. Deletions only ever lower a count, so collisions must be fixed by
   pushing counts DOWN. Sort counts from largest to smallest and keep a
   ceiling: the highest value the current count is still allowed to take.
3. The largest count keeps its value (lowering it would never help). Every
   next count is capped at (previous kept value - 1), floored at 0. If it
   is above the cap, delete down to the cap and pay the difference.
4. Once the cap hits 0, every remaining character is deleted entirely,
   which is allowed because frequency 0 does not count as a duplicate.

Why greedy works: processing from the top, each count is lowered only to
the largest still-free value. Leaving it any higher is impossible (it would
collide), and lowering it further only wastes deletions and shrinks the
room for the counts after it. An exchange argument shows no other
assignment of distinct targets costs less.

Complexity: O(n) to count + O(26 log 26) to sort = O(n) time, O(1) space.
"""

from collections import Counter


class Solution:
    def minDeletions(self, s: str) -> int:
        deletions = 0
        cap = float("inf")  # highest frequency the next letter may keep
        for f in sorted(Counter(s).values(), reverse=True):
            keep = min(f, cap)
            deletions += f - keep
            cap = max(keep - 1, 0)
        return deletions


if __name__ == "__main__":
    s = Solution()
    assert s.minDeletions("aab") == 0
    assert s.minDeletions("aaabbbcc") == 2
    assert s.minDeletions("ceabaacb") == 2
    assert s.minDeletions("abcdef") == 5  # all 1s -> keep one, delete the rest
    assert s.minDeletions("bbcebab") == 2
    for word in ["aab", "aaabbbcc", "ceabaacb"]:
        print(f"1647 OK: {word!r} -> {s.minDeletions(word)}")
