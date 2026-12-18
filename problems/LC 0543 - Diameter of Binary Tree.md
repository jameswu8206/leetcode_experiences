---
type: experience
status: historical
updated: 2026-12-18
problem: 543
difficulty: Easy
pattern: Post-order tree DP; return one arm, record the bend
result: solved-with-help
aliases: [LeetCode 543, diameter of binary tree, diameterOfBinaryTree, tree height, post-order, bottom-up, gain and bend]
---
# LC 543: Diameter of Binary Tree

The idea was right: return the longer arm, record the bend at each node. What
went wrong was the **direction**. Heights are about the subtree, so they come
**up** from the children as return values. They are not passed **down** as a
running depth.

## Problem and pattern

Return the number of edges on the longest path between any two nodes. The path
does not have to go through the root.

**Pattern:** the same "return one arm, record the bend" as
[LC 124](LC%200124%20-%20Binary%20Tree%20Maximum%20Path%20Sum.md), with every
node worth 1 and no clamp at 0.

## My approach

~~~python
def diameterOfBinaryTree(self, root):
    self.best = 0
    def height(node):            # nodes on the longest downward arm
        if node is None:
            return 0
        l = height(node.left)
        r = height(node.right)
        if l + r > self.best:
            self.best = l + r    # bend at this node, counted in edges
        return 1 + max(l, r)     # only one arm continues up
    height(root)
    return self.best
~~~

`l` counts nodes on the left arm, and each of them has exactly one edge going up
toward this node. So `l + r` is the number of edges of the bend. O(n) time,
O(h) stack.

## Mistakes, in order

| # | What I did | Why it is wrong | Fix |
| --- | --- | --- | --- |
| 1 | `walk(root, cur)` passed `cur += 1` down | That is the depth from the root. The bend needs the heights **below** the node | Take only `node`; get heights from the children's return values |
| 2 | `while node is not None:` around the recursive calls, with `node` never changing | Infinite loop. One call handles one node, and the recursion is the loop | No loop in the helper |
| 3 | Base case on the leaf | A node with one child calls `walk(None)` and crashes | `if node is None: return 0` (same mistake as 226) |
| 4 | No update of `self.length`, `walk` never called, nothing returned | The idea in words was never put into the code | Record `l + r`, call `height(root)`, return `best` |

## Mental model

~~~
        1          height(None) = 0
       / \         height(4) = height(5) = height(3) = 1
      2   3        at 2: l=1, r=1 → bend 2 (4-2-5), return 2
     / \           at 1: l=2, r=1 → bend 3 (4-2-1-3), return 3
    4   5          answer = max bend = 3
~~~

A call can't return until both children have returned, so values build up
from the bottom (**post-order**).

| Answer depends on | Information flows | Example |
| --- | --- | --- |
| path from the root (depth, sum from root) | down, as an argument | 112, 437 running sum |
| the subtree (height, bend, count) | up, as a return value | 543, 124, 104, 110 |

## Reshape and transfer

- **Wrong model:** walk down counting depth, and try to compare branches on the
  way.
- **Reshape:** `f(node) = combine(f(left), f(right))`. Each call returns the
  extendable part (one arm) and writes the final part (the bend) to a shared max.
- **Transfers to:** 104 (height only), 110 (balanced: compare `l`, `r`),
  687 (same arm/bend, extend only on equal values), 124, 2246.

## Next step

Do 110 and 687 without looking: decide first whether each quantity goes down
(an argument) or up (a return value), then write the three lines: base case,
record, return.

## Evidence

Claude project chat "leetcoding", 2026-12-18. James stated the arm/bend idea
himself. The review gave a skeleton with three blanks, and he filled in the
return and the record, then reported it passed. Python 3: it matched an
all-pairs BFS brute force on 3,000 random trees with 1–40 nodes.
