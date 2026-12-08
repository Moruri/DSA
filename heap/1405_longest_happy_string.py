"""
LeetCode 1405: Longest Happy String
Difficulty: Medium
Topic: Heap / Greedy with a Max-Heap

Problem
-------
A string is happy if it uses only 'a', 'b', 'c' and never contains "aaa",
"bbb" or "ccc". Given counts a, b, c, build the LONGEST happy string that
uses at most a 'a's, b 'b's and c 'c's. Return any valid answer ("" if none).

Examples:
  a=1, b=1, c=7 -> "ccaccbcc" (length 8)
  a=7, b=1, c=0 -> "aabaa"    (length 5)

Approach (thought process)
--------------------------
1. Intuition: the letter with the most copies left is the one most likely
   to be stranded at the end, so we want to spend it as fast as the rules
   allow. That screams "always pick the max" -> a max-heap of (count, ch).
2. The only rule is "no three in a row". So pop the largest letter:
   - If the last two characters we wrote are already that letter, we may
     NOT use it. Instead pop the second-largest letter, write ONE of it
     (just enough to break the run), and push both back.
   - If there is no second letter, we're stuck: stop.
   - Otherwise write the largest letter once and push it back if any remain.
3. Why one character at a time? Writing a single char and re-checking the
   heap lets the counts rebalance naturally: the big pile gets two, a small
   pile gets one as a separator, repeat. Greedily using the biggest pile
   whenever legal never hurts, because any separator we save is worth more
   later when the big pile would otherwise be blocked.

Why it works: we only stop when the single remaining letter is blocked by
its own run of two. At that point no arrangement could place more of it,
since every remaining copy needs a different letter in front of it, and
we spent separators only when strictly necessary.

Complexity: O(a + b + c) time (heap has at most 3 items, so each push/pop
is O(1)), O(1) extra space besides the output.
"""

import heapq


class Solution:
    def longestDiverseString(self, a: int, b: int, c: int) -> str:
        heap = [(-cnt, ch) for cnt, ch in ((a, "a"), (b, "b"), (c, "c")) if cnt]
        heapq.heapify(heap)
        out = []
        while heap:
            cnt1, ch1 = heapq.heappop(heap)
            if len(out) >= 2 and out[-1] == out[-2] == ch1:
                if not heap:
                    break  # only the blocked letter is left
                cnt2, ch2 = heapq.heappop(heap)
                out.append(ch2)  # one separator breaks the run
                if cnt2 + 1:
                    heapq.heappush(heap, (cnt2 + 1, ch2))
                heapq.heappush(heap, (cnt1, ch1))
            else:
                out.append(ch1)
                if cnt1 + 1:
                    heapq.heappush(heap, (cnt1 + 1, ch1))
        return "".join(out)


def is_happy(s: str, a: int, b: int, c: int) -> bool:
    if s.count("a") > a or s.count("b") > b or s.count("c") > c:
        return False
    return all(t not in s for t in ("aaa", "bbb", "ccc"))


if __name__ == "__main__":
    sol = Solution()
    cases = [((1, 1, 7), 8), ((7, 1, 0), 5), ((2, 2, 1), 5), ((0, 0, 3), 2), ((0, 0, 0), 0)]
    for (a, b, c), expected_len in cases:
        s = sol.longestDiverseString(a, b, c)
        assert is_happy(s, a, b, c), (a, b, c, s)
        assert len(s) == expected_len, (a, b, c, s)
        print(f"a={a}, b={b}, c={c} -> {s!r} (len {len(s)})")
    print("All tests passed.")
