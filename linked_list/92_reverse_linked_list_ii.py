"""
LeetCode 92: Reverse Linked List II
Difficulty: Medium
Topic: Linked List / In-place Sublist Reversal

Problem
-------
Given the head of a singly linked list and positions left <= right
(1-indexed), reverse the nodes from position left to right and return the
new head. Do it in one pass.

Examples:
  1->2->3->4->5, left=2, right=4 -> 1->4->3->2->5
  5, left=1, right=1             -> 5

Approach (thought process)
--------------------------
1. Use a dummy node before head so reversing from position 1 needs no
   special case.
2. Walk "prev" to the node just before position left. Let "curr" be the
   first node of the segment; it will end up as the segment's tail.
3. Head insertion: repeat (right - left) times -- take the node right after
   curr, unhook it, and insert it directly after prev:
       nxt = curr.next
       curr.next = nxt.next
       nxt.next = prev.next
       prev.next = nxt
   Each move pushes one more node to the front of the segment, so after
   all moves the segment is reversed, while curr has drifted to its end
   still pointing at the rest of the list.
4. Return dummy.next.

Why it works: prev never moves and curr's identity never changes, so the
connections to the untouched prefix and suffix stay correct after every
single step -- the list is always valid, just progressively more reversed.

Complexity: O(n) time (one pass up to right), O(1) extra space.
"""

from typing import List, Optional


class ListNode:
    def __init__(self, val: int = 0, next: "Optional[ListNode]" = None):
        self.val = val
        self.next = next


class Solution:
    def reverseBetween(self, head: Optional[ListNode], left: int, right: int) -> Optional[ListNode]:
        dummy = ListNode(0, head)
        prev = dummy
        for _ in range(left - 1):
            prev = prev.next
        curr = prev.next  # becomes the tail of the reversed segment
        for _ in range(right - left):
            nxt = curr.next
            curr.next = nxt.next
            nxt.next = prev.next
            prev.next = nxt
        return dummy.next


def build(vals: List[int]) -> Optional[ListNode]:
    dummy = ListNode()
    tail = dummy
    for v in vals:
        tail.next = ListNode(v)
        tail = tail.next
    return dummy.next


def to_list(node: Optional[ListNode]) -> List[int]:
    out = []
    while node:
        out.append(node.val)
        node = node.next
    return out


if __name__ == "__main__":
    s = Solution()
    assert to_list(s.reverseBetween(build([1, 2, 3, 4, 5]), 2, 4)) == [1, 4, 3, 2, 5]
    assert to_list(s.reverseBetween(build([5]), 1, 1)) == [5]
    assert to_list(s.reverseBetween(build([3, 5]), 1, 2)) == [5, 3]
    assert to_list(s.reverseBetween(build([1, 2, 3, 4, 5]), 1, 5)) == [5, 4, 3, 2, 1]
    assert to_list(s.reverseBetween(build([1, 2, 3, 4, 5]), 3, 3)) == [1, 2, 3, 4, 5]
    print("[1..5], left=2, right=4 ->", to_list(s.reverseBetween(build([1, 2, 3, 4, 5]), 2, 4)))
    print("All tests passed.")
