---
type: experience
status: historical
updated: 2026-12-05
problem: 226
difficulty: Easy
pattern: tree recursion; base case on the empty tree
result: solved
aliases: [LeetCode 226, invert binary tree, mirror binary tree, swap children, base case on None, empty-tree base case]
---
# LC 226: Invert Binary Tree

The swap-then-recurse idea was right from the first attempt. Every crash after
that came from one choice: using the **leaf** as the base case instead of the
**empty tree** (`None`). With a `None` base case, the one-child and leaf cases
disappear, because swapping a subtree with `None` is still a valid swap.

## Problem and pattern

Mirror a binary tree: at every node, the left and right subtrees trade places.
Return the root.

**Pattern:** tree recursion. One call fixes its own node (swap the two
children) and trusts the calls on the children to fix their subtrees. Order does
not matter here (swap before or after recursing both work), because a node's
swap does not depend on what its children return.

~~~text
     4                 4
   /   \             /   \
  2     7    →      7     2
 / \   / \         / \   / \
1   3 6   9       9   6 3   1
~~~

## My approach

Accepted code (James's, unchanged apart from the docstring):

~~~python
class Solution(object):
    def invertTree(self, root):
        ls = []                      # unused, left over from attempt 3
        def invert(node):
            if node is None:
                return node
            if node.left is None and node.right is None:
                return node
            elif node.left is None and node.right is not None:
                node.left = node.right
                node.right = None
                invert(node.left)
            elif node.left is not None and node.right is None:
                node.right = node.left
                node.left = None
                invert(node.right)
            else:
                left = node.left
                right = node.right
                node.left = right
                node.right = left
                invert(node.left)
                invert(node.right)
        invert(root)
        return root
~~~

Correct, O(n) time, O(h) recursion stack (h = tree height; h = n for a chain).

Once `if node is None: return` is in place, the three special branches are all
the general swap with some children equal to `None`, so they collapse:

~~~python
class Solution(object):
    def invertTree(self, root):
        if root is None:
            return None
        root.left, root.right = self.invertTree(root.right), self.invertTree(root.left)
        return root
~~~

The tuple assignment evaluates the whole right-hand side before assigning, so no
temporary variable is needed. Because `invertTree` already returns the subtree
root, it can recurse on itself; no helper is needed.

## Mistakes, in order

| # | What I did | Why it is wrong | Fix |
| --- | --- | --- | --- |
| 1 | Called `invertTree(node.left)` inside the method; no `return` at the end | `invertTree` is a method, so the bare name is not defined: `NameError`. Falling off the end returns `None`. | `self.invertTree(...)`, or a nested helper; `return root` |
| 2 | Nested helper, base case "leaf" (`left` and `right` both `None`); still no `return root` | A node with **one** child recurses into the missing side: `invert(None)` reads `None.left` → `AttributeError`. An empty input tree `[]` crashes the same way. | Base case on `node is None` |
| 3 | Collected leaves in a list and returned `ls.reverse` | The task mutates the tree in place; a list of leaves is not a tree. `ls.reverse` without `()` is the method object, and `reverse()` returns `None` anyway. | Return `root` |
| 4 | Same as 3 but `return root` | Correct output on full trees; still crashes on a one-child node or `[]` (re-run: crashes on `[]`, `[1,2]`, `[1,null,2]`). | Base case on `None` |
| 5 | Added explicit one-child branches; called `invert(root, ls)` | Branches fix the crash but `invert` takes one argument now: `TypeError`. The empty tree still crashes (`None.left` at the first check). | Match the call to the signature |
| 6 | Added `if node is None: return node` first | Accepted. The leaf and one-child branches are now redundant. | Simplify to the swap |

## Mental model

- **Base case = the smallest input, which is the empty tree, not the leaf.**
  A leaf base case leaves every "one child is missing" shape unhandled, and you
  end up writing a branch for each shape. With `None` as the base case, a leaf is
  just a node whose two recursive calls return immediately.
- **Missing children are values too.** Swapping `subtree` with `None` is a valid
  swap; there is nothing special to handle.
- **Mutate-in-place still returns the root.** LeetCode reads the return value,
  so a function that only mutates returns `None` and fails.

Concept background: [recursion and the call stack](https://github.com/jameswu8206/Brain-wiki-james/blob/main/Concepts/Scientific%20Computing%20and%20Software/C%20Algorithm%20Patterns%20and%20Data%20Structures.md#recursion-and-euclidean-gcd).

## Next step

1. Rewrite it iteratively with a queue (BFS): pop a node, swap its children,
   push the non-`None` children. Same O(n), no recursion-depth limit.
2. Same template, one sentence first ("a call returns ___ about its subtree"):
   **LC 104** Maximum Depth, **LC 100** Same Tree, **LC 101** Symmetric Tree
   (two pointers moving in mirror directions, close to this problem), then
   **LC 543** Diameter.

## Evidence

Claude project chat "leetcoding", 2026-12-05. James pasted six attempts and
reported the last as accepted. The final code, the simplified version and
attempt 4 were re-run in Python 3 on `[4,2,7,1,3,6,9]`, `[2,1,3]`, `[]`,
`[1,2]`, `[1,null,2]`, `[1,2,3,4,null,null,5]`: final and simplified matched on
all six; attempt 4 crashed on the four inputs with a missing child. Errors for
attempts 1, 3 and 5 are read from the code, not run.
