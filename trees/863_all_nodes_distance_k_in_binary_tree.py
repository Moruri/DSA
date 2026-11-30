"""LeetCode 863 - All Nodes Distance K in Binary Tree (Medium)

Thought process:
1. Distance k from target can go down (into target's subtrees) *and* up
   through its parent and then down a sibling branch. A tree only gives us
   child pointers, so "up" moves are the hard part.
2. Fix that by turning the tree into an undirected graph: one DFS records
   parent[node] for every node. Now each node has up to three neighbours:
   left, right, parent.
3. Run BFS from target, layer by layer, with a visited set so we never walk
   back the way we came. After exactly k layers, the queue holds every node
   at distance k.
4. Why BFS: in an unweighted graph BFS layers are exact shortest distances,
   and in a tree the shortest path between two nodes is the only path.

Complexity: O(n) time (one DFS + one BFS), O(n) space for parents/visited.
"""
from collections import deque
from typing import Dict, List, Optional


class TreeNode:
    def __init__(self, val: int = 0, left: "Optional[TreeNode]" = None,
                 right: "Optional[TreeNode]" = None):
        self.val = val
        self.left = left
        self.right = right


def distance_k(root: Optional[TreeNode], target: TreeNode, k: int) -> List[int]:
    parent: Dict[TreeNode, Optional[TreeNode]] = {root: None}
    stack = [root]
    while stack:
        node = stack.pop()
        for child in (node.left, node.right):
            if child:
                parent[child] = node
                stack.append(child)

    queue = deque([target])
    seen = {target}
    for _ in range(k):
        for _ in range(len(queue)):
            node = queue.popleft()
            for nxt in (node.left, node.right, parent[node]):
                if nxt and nxt not in seen:
                    seen.add(nxt)
                    queue.append(nxt)
    return sorted(node.val for node in queue)


def build(values: List[Optional[int]]) -> Dict[int, TreeNode]:
    """Build a tree from level-order values; return val -> node map."""
    nodes = [TreeNode(v) if v is not None else None for v in values]
    kids = iter(nodes[1:])
    for node in nodes:
        if node:
            node.left = next(kids, None)
            node.right = next(kids, None)
    return {n.val: n for n in nodes if n}


if __name__ == "__main__":
    t = build([3, 5, 1, 6, 2, 0, 8, None, None, 7, 4])
    assert distance_k(t[3], t[5], 2) == [1, 4, 7]
    assert distance_k(t[3], t[5], 0) == [5]
    assert distance_k(t[3], t[7], 3) == [3, 6]
    assert distance_k(t[3], t[6], 4) == [0, 8]
    single = build([1])
    assert distance_k(single[1], single[1], 3) == []
    print(distance_k(t[3], t[5], 2))
    print("All Distance K tests passed.")
