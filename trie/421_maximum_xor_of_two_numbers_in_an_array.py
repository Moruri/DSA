"""
LeetCode 421: Maximum XOR of Two Numbers in an Array
Difficulty: Medium
Topic: Trie / Bitwise Trie (greedy bit-by-bit)

Problem
-------
Given an integer array nums (0 <= nums[i] < 2^31), return the maximum value
of nums[i] XOR nums[j] for 0 <= i <= j < n.

Example:
  nums = [3, 10, 5, 25, 2, 8]  ->  28   (5 XOR 25 = 00101 ^ 11001 = 11100)

Approach (thought process)
--------------------------
1. Brute force tries every pair: O(n^2). With n up to 2 * 10^5 that is too
   slow, so we need to answer "which earlier number XORs best with x?"
   quickly.
2. XOR is decided bit by bit, and a higher bit always outweighs all lower
   bits combined (2^k > 2^(k-1) + ... + 1). So the best partner for x is the
   one that disagrees with x on the HIGHEST possible bit, then on the next
   highest, and so on. That is a greedy walk from bit 30 down to bit 0.
3. A binary trie stores every number as a 31-step path of 0/1 edges, most
   significant bit first. To find x's best partner, walk the trie and at
   each level prefer the child with the OPPOSITE bit to x's bit (that bit
   of the XOR becomes 1). Only if it does not exist take the same bit (that
   XOR bit is 0).
4. Insert each number, then query it against everything inserted so far
   (inserting first means x can pair with itself for XOR 0, which is a safe
   lower bound). Keep the best answer.

Why the greedy is right: at each level, taking the opposite branch locks in
a 1 at that bit. No choice further down can make up for a 0 there, because
every lower bit together is worth less than this one.

Complexity: O(n * 31) = O(n) time; O(n * 31) trie nodes of space.
"""

BITS = 31


class Solution:
    def findMaximumXOR(self, nums: list[int]) -> int:
        root: dict = {}
        best = 0
        for x in nums:
            # insert x, most significant bit first
            node = root
            for b in range(BITS - 1, -1, -1):
                node = node.setdefault((x >> b) & 1, {})
            # greedy query: prefer the opposite bit at every level
            node, cur = root, 0
            for b in range(BITS - 1, -1, -1):
                bit = (x >> b) & 1
                if 1 - bit in node:
                    cur |= 1 << b
                    node = node[1 - bit]
                else:
                    node = node[bit]
            best = max(best, cur)
        return best


if __name__ == "__main__":
    import random

    s = Solution()
    assert s.findMaximumXOR([3, 10, 5, 25, 2, 8]) == 28
    assert s.findMaximumXOR([14, 70, 53, 83, 49, 91, 36, 80, 92, 51, 66, 70]) == 127
    assert s.findMaximumXOR([0]) == 0
    assert s.findMaximumXOR([2**31 - 1, 0]) == 2**31 - 1
    for _ in range(200):
        arr = [random.randrange(0, 1 << 12) for _ in range(random.randint(1, 30))]
        assert s.findMaximumXOR(arr) == max(a ^ b for a in arr for b in arr)
    print("421 OK: [3, 10, 5, 25, 2, 8] ->", s.findMaximumXOR([3, 10, 5, 25, 2, 8]))
