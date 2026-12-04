"""
LeetCode 1209: Remove All Adjacent Duplicates in String II
Difficulty: Medium
Topic: Stack / Run-Length Counting

Problem
-------
Given a string s and an integer k, repeatedly remove k adjacent equal
letters until no more removals are possible. Return the final string
(it is unique).

Example:
  s = "deeedbbcccbdaa", k = 3  ->  "aa"
  (remove "eee" and "ccc" -> "ddbbbdaa", remove "bbb" -> "dddaa",
   remove "ddd" -> "aa")

Approach (thought process)
--------------------------
1. Brute force rescans the string after every deletion: O(n^2 / k) or
   worse. The pain point is that a deletion can glue two runs together
   ("dd" + "bbb" + "d" -> "ddd"), so we need to "look back" cheaply.
2. A stack is exactly a cheap look-back. But pushing single characters
   means counting the top run every time. Instead push run-length pairs
   [char, count]: the top of the stack is always the current run.
3. For each character c:
     - if the top run has the same char, bump its count;
     - otherwise push [c, 1].
   When the top count reaches k, pop it - that run vanishes, and the run
   underneath becomes the top again, so a later matching char naturally
   extends it. This handles the chain reactions for free.
4. Rebuild the answer by expanding each pair char * count.

Why it works: the stack always holds the fully-reduced prefix, encoded as
runs where every count is < k and adjacent runs have different chars.
Appending one char either extends the last run or starts a new one; the
only possible new removal is the last run hitting k.

Complexity: O(n) time (each char pushed/updated once, each run popped at
most once), O(n) space for the stack.
"""


class Solution:
    def removeDuplicates(self, s: str, k: int) -> str:
        stack: list[list] = []  # [char, run_length]
        for c in s:
            if stack and stack[-1][0] == c:
                stack[-1][1] += 1
                if stack[-1][1] == k:
                    stack.pop()  # the run disappears; the run below is exposed
            else:
                stack.append([c, 1])
        return "".join(c * n for c, n in stack)


if __name__ == "__main__":
    s = Solution()
    assert s.removeDuplicates("abcd", 2) == "abcd"
    assert s.removeDuplicates("deeedbbcccbdaa", 3) == "aa"
    assert s.removeDuplicates("pbbcggttciiippooaais", 2) == "ps"
    assert s.removeDuplicates("aaaa", 2) == ""
    assert s.removeDuplicates("abba", 2) == ""
    print("1209 all tests passed")
