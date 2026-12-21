---
type: experience
status: historical
updated: 2026-12-21
problem: 538
difficulty: Medium
pattern: BST traversal with a running state
result: solved
aliases: [LeetCode 538, LeetCode 1038, convert BST, greater sum tree, BST in-order]
---
# LC 538: Convert BST to Greater Tree

Visit a BST right → node → left and values arrive from largest to smallest, so
"sum of everything larger or equal" is one running total. My first version, solved alone
in one shot, worked on **any** binary tree with distinct values: the clue that it ignored
the BST order.

## Problem and pattern

Replace each node's value with the sum of all values greater than or equal to it.
Values are distinct.

**Pattern:** traversal with a running state. A BST stores its values in sorted
order, so a suitable visiting order makes the answer a running value.

## My approach

### Version 1: dict of sums, two walks (no hints)

1. `walk`: keep `{value: sum so far}`. Each new node adds itself to every smaller
   value seen, and collects every larger value seen. Each pair is handled once,
   when the later of the two arrives.
2. `update`: a second walk replaces each value with its sum. Writing only after all
   sums are done means no original value is lost early.

O(n²) time, O(n) space.

~~~python
def convertBST(self, root):
    self.ls = {}
    def walk(root):
        if not root:
            return
        if root.val not in self.ls:
            self.ls[root.val] = root.val
            for i in self.ls:
                if root.val > i:
                    self.ls[i] += root.val
                if i > root.val:
                    self.ls[root.val] += i
        walk(root.left)
        walk(root.right)
    walk(root)
    def update(root):
        if not root:
            return
        if root.val in self.ls:
            root.val = self.ls[root.val]
        update(root.left)
        update(root.right)
    update(root)
    return root
~~~

### Version 2: reverse in-order, one walk (with help)

O(n) time, O(h) space for the call stack.

~~~python
def convertBST(self, root):
    self.total = 0
    def walk(node):
        if not node:
            return
        walk(node.right)            # everyone larger
        self.total += node.val      # me
        node.val = self.total
        walk(node.left)             # everyone smaller
    walk(root)
    return root
~~~

Overwriting at once is safe: the original value is already in `total`, and no later
node reads this node's value.

## Mistakes, in order

Version 1 had no wrong answers, only inefficiencies (1, 2). Rows 3 to 5 are from the way to version 2.

| # | What I did | Why it costs | Fix |
| --- | --- | --- | --- |
| 1 | Compared each node with all values seen | n²/2 pair checks; the BST already knows who is larger | Use the order of the tree |
| 2 | `left = walk(...)`, `left = update(...)` | The functions return nothing, so the names are unused | Call without assigning |
| 3 | Start at the root, add going left and subtract going right | Misses inner subtrees: 18 instead of 13 at node 6 (5 still included), 23 instead of 25 at node 1 (2 missing) | Start at the largest value; only ever add |
| 4 | Summed `root.left` for the root's answer | Those are the smaller values | Larger values are on the right |
| 5 | Overwrote `root.val`, then used it as the original | The original value is lost | Add to the total first, then write |

## Mental model

~~~
        4            visit:  7   6   5   4   2   1   0
      /   \          total:  7  13  18  22  24  25  25
     1     6
    / \   / \        each node: larger ones first, then me, then smaller ones
   0   2 5   7
~~~

The place of the "me" lines sets the order: before both calls = pre-order, between =
in-order, after both = post-order. A node works when its **first** call returns, not after both.

Base case on `None`, one call per node, helper calls itself on both children:
the tree-recursion shape from 226 / 236 / 543 is now automatic.

## Reshape and transfer

- **Overcomplicated model:** "each node must be compared with every other node".
- **Reshape:** same as 238: do not recompute an aggregate per element; choose an
  order in which it is a running value.
- **Transfers to:** 1038 (same problem), 230, 98, 530 (all use BST order).

## Next step

230 (in-order, stop at the k-th) and 98 (in-order must increase) without looking; then
an iterative version with an explicit stack.

## Evidence

Claude project chat "leetcoding", 2026-12-21. James wrote version 1 without hints and
reported one-shot success. Version 2: Claude gave the visiting order and a skeleton with
two blanks; James filled in the calls and reported that it works. Python 3: both versions matched a brute force on 5,000 random BSTs
(0–15 nodes, distinct values). On a random 10,000-node BST: 4.8 s, against 0.002 s for
an O(n) reference.
