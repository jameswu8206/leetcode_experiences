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

First tree problem solved alone in one shot: collect with one walk, write back
with a second. The version works on **any** binary tree with distinct values,
which is the clue that it does not use the BST order yet.

## Problem and pattern

Replace each node's value with the sum of all values greater than or equal to it.
Values are distinct.

**Pattern:** traversal with a running state. A BST stores its values in sorted
order, so a suitable visiting order makes the answer a running value.

## My approach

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

## Mistakes, in order

No wrong answers. Inefficiencies:

| # | What I did | Why it costs | Fix |
| --- | --- | --- | --- |
| 1 | Compared each node with all values seen | n²/2 pair checks; the BST already knows who is larger | Use the order of the tree |
| 2 | `left = walk(...)`, `left = update(...)` | The functions return nothing, so the names are unused | Call without assigning |

## Mental model

Base case on `None`, one call per node, helper calls itself on both children:
the tree-recursion shape from 226 / 236 / 543 is now automatic.

## Reshape and transfer

- **Overcomplicated model:** "each node must be compared with every other node".
- **Reshape:** same as 238: do not recompute an aggregate per element; choose an
  order in which it is a running value.
- **Transfers to:** 1038 (same problem), 230, 98, 530 (all use BST order).

## Next step

O(n) version, as a hint: in which order would you visit the nodes so that everything
larger has already been seen? Then one number replaces the dictionary, and one walk
replaces two.

## Evidence

Claude project chat "leetcoding", 2026-12-21. James wrote it without hints and
reported one-shot success. Python 3: matched a brute force on 5,000 random BSTs
(0–15 nodes, distinct values). On a random 10,000-node BST: 4.8 s, against 0.002 s for
an O(n) reference.
