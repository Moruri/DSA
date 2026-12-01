"""LeetCode 61 - Rotate List (Medium)

Problem: rotate a singly linked list to the right by k places.
Example: 1->2->3->4->5, k=2  =>  4->5->1->2->3

Thought process:
1. Rotating right by k just means: the last k nodes move to the front.
   Rotating by the length n gives the same list back, so only k % n matters
   (k can be huge, e.g. 2 * 10^9 - never simulate it step by step).
2. One walk finds both the length n and the tail node.
3. Close the list into a ring: tail.next = head. Now "rotation" is only a
   question of where to cut the ring.
4. The new tail is the node at position n - k % n - 1 (0-indexed) from the
   old head; the node after it is the new head. Walk there, cut, done.
5. Edge cases fall out naturally: empty list / single node / k % n == 0
   return the original head before any rewiring.

Why it works: the ring keeps the relative order of every node; cutting it
right before the (n - k)-th node makes that node first, which is exactly
the definition of a right rotation by k.

Complexity: O(n) time (at most two passes), O(1) extra space.
"""
from typing import List, Optional


class ListNode:
    def __init__(self, val: int = 0, next: "Optional[ListNode]" = None):
        self.val = val
        self.next = next


def rotate_right(head: Optional[ListNode], k: int) -> Optional[ListNode]:
    if head is None or head.next is None:
        return head

    # 1) length + tail in one pass
    n, tail = 1, head
    while tail.next:
        tail = tail.next
        n += 1

    k %= n
    if k == 0:
        return head

    # 2) close the ring, 3) walk to the new tail and cut
    tail.next = head
    new_tail = head
    for _ in range(n - k - 1):
        new_tail = new_tail.next
    new_head = new_tail.next
    new_tail.next = None
    return new_head


def _build(vals: List[int]) -> Optional[ListNode]:
    dummy = ListNode()
    cur = dummy
    for v in vals:
        cur.next = ListNode(v)
        cur = cur.next
    return dummy.next


def _to_list(node: Optional[ListNode]) -> List[int]:
    out = []
    while node:
        out.append(node.val)
        node = node.next
    return out


if __name__ == "__main__":
    cases = [
        ([1, 2, 3, 4, 5], 2, [4, 5, 1, 2, 3]),
        ([0, 1, 2], 4, [2, 0, 1]),                 # k > n -> k % n = 1
        ([1, 2], 2, [1, 2]),                       # full turn
        ([], 3, []),
        ([7], 99, [7]),
        ([1, 2, 3], 2_000_000_000, [2, 3, 1]),     # huge k
    ]
    for vals, k, want in cases:
        assert _to_list(rotate_right(_build(vals), k)) == want, (vals, k)
    print("61 Rotate List: all tests passed")
