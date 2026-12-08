r"""
LeetCode 113: Path Sum II
Difficulty: Medium
Topic: Trees / DFS + Backtracking

Problem
-------
Given the root of a binary tree and an integer targetSum, return every
root-to-leaf path whose node values add up to targetSum. Each path is a
list of node values.

Example:
        5
       / \
      4   8
     /   / \
    11  13  4
   /  \    / \
  7    2  5   1
  targetSum = 22 -> [[5, 4, 11, 2], [5, 8, 4, 5]]

Approach (thought process)
--------------------------
1. "Every root-to-leaf path" means we must visit every path, so a DFS that
   carries the path so far is the natural shape.
2. Instead of carrying the running sum, carry the REMAINING target:
   subtract node.val on the way down. At a leaf, the path works exactly
   when the remainder is 0. (Values can be negative, so we can't prune
   early when the remainder goes below zero.)
3. Backtracking keeps memory small: use ONE shared list. Append the node
   on entry, recurse into children, pop on exit. When we hit a valid leaf
   we copy the list (path[:]) into the answer, because the shared list
   will keep changing afterward.
4. The leaf check matters: a node with one child is not an end point, so
   only test the remainder when both children are missing.

Why it works: DFS enumerates every root-to-leaf path exactly once, and the
append/pop pairing guarantees the shared list always equals the path from
the root to the current node.

Complexity: O(n * h) time in the worst case (n nodes visited, plus copying
paths of length up to h for each matching leaf), O(h) extra space for the
recursion and the shared path, where h is the tree height.
"""

from typing import List, Optional


class TreeNode:
    def __init__(self, val: int = 0, left: "TreeNode" = None, right: "TreeNode" = None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def pathSum(self, root: Optional[TreeNode], targetSum: int) -> List[List[int]]:
        result: List[List[int]] = []
        path: List[int] = []

        def dfs(node: Optional[TreeNode], remaining: int) -> None:
            if not node:
                return
            path.append(node.val)
            remaining -= node.val
            if not node.left and not node.right:
                if remaining == 0:
                    result.append(path[:])  # snapshot: path keeps changing
            else:
                dfs(node.left, remaining)
                dfs(node.right, remaining)
            path.pop()  # backtrack

        dfs(root, targetSum)
        return result


def build(values: List[Optional[int]]) -> Optional[TreeNode]:
    """Build a tree from LeetCode-style level-order list."""
    if not values or values[0] is None:
        return None
    root = TreeNode(values[0])
    queue, i = [root], 1
    while queue and i < len(values):
        node = queue.pop(0)
        for side in ("left", "right"):
            if i < len(values) and values[i] is not None:
                child = TreeNode(values[i])
                setattr(node, side, child)
                queue.append(child)
            i += 1
    return root


if __name__ == "__main__":
    sol = Solution()
    tree = build([5, 4, 8, 11, None, 13, 4, 7, 2, None, None, 5, 1])
    assert sol.pathSum(tree, 22) == [[5, 4, 11, 2], [5, 8, 4, 5]]
    assert sol.pathSum(build([1, 2, 3]), 5) == []
    assert sol.pathSum(build([1, 2]), 1) == []          # root is not a leaf
    assert sol.pathSum(build([-2, None, -3]), -5) == [[-2, -3]]
    assert sol.pathSum(None, 0) == []
    print(sol.pathSum(tree, 22))
    print("All tests passed.")
