---
type: experience
status: historical
updated: 2026-12-13
problem: 124
difficulty: Hard
pattern: Post-order tree DP; return one arm, record the bend
result: solved-with-help
aliases: [LeetCode 124, binary tree maximum path sum, maxPathSum, gain, bend, return one arm record the bend, nonlocal best, top node of a path]
---
# LC 124: Binary Tree Maximum Path Sum

One return value cannot do two jobs. Each node **returns** its best downward
arm (the parent can extend it) and **records** its bend
`val + left_arm + right_arm` in a shared max (it can never be extended). Every
path has exactly one top node, and it is counted there.

## Problem and pattern

Maximum sum over all paths (any node to any node, no node repeated) in a binary
tree. Values can be negative; the path has at least one node.

**Pattern: post-order tree DP with two quantities**: `gain(node)` returned,
`bend(node)` recorded globally.

## My approach

Accepted version (correct, but branchy):

~~~python
def maxPathSum(self, root):
    self.large_sub = float('-inf')
    def run_down(root):
        largest = float('-inf')
        if root is None:
            return None
        elif root.left is None and root.right is None:
            return root.val
        left = run_down(root.left)
        right = run_down(root.right)
        if left is not None and right is not None:
            gain = max(root.val, root.val + left, root.val + right)
            best = max(gain, left, right, left + right + root.val)
            self.large_sub = max(self.large_sub, best)
            return gain
        elif left is not None:
            self.large_sub = max(self.large_sub, left)
            return max(root.val, root.val + left)
        else:
            self.large_sub = max(self.large_sub, right)
            return max(root.val, root.val + right)
    final = run_down(root)
    return max(final, self.large_sub)
~~~

(Condensed from the submitted form; same logic.) Each node's own best is
recorded **one level up** (the parent records `left`/`right`) and the root's by
the final `max`. Correct, but the invariant is spread across caller and callee.

Clean form, the same logic with `0` as the neutral gain:

~~~python
def maxPathSum(self, root):
    best = float('-inf')
    def gain(node):
        nonlocal best
        if not node:
            return 0
        l = max(gain(node.left), 0)     # a negative arm is never worth taking
        r = max(gain(node.right), 0)
        best = max(best, node.val + l + r)   # bend: record here
        return node.val + max(l, r)          # one arm: return to parent
    gain(root)
    return best
~~~

O(n) time, O(h) stack.

## Mistakes, in order

| # | What I did | Why it is wrong | Fix |
| --- | --- | --- | --- |
| 1 | Returned "best path anywhere in this subtree"; parent did `left + root.val` | That path may bend through the child (child would get 3 edges) or not touch the child at all. `[1,2,null,3,4]`: left returns `3+2+4 = 9`, root claims `10` (`3-2-4-1`, not a path); correct is 9 | Two quantities: return the arm, record the bend |
| 2 | `None` as "no child" → 4 branches (leaf, left only, right only, both) | Branches exist only because `None` is not neutral for `+` and `max` | Missing child gain = `0`, clamp `max(gain, 0)`: one formula |
| 3 | Asked: is "the best is just inside `l` or `r`" (no bend, no extend) covered? | It is: that path's **top node** is inside the subtree and recorded its own bend when visited | "Every object has one canonical place where it is counted" |

## Mental model

~~~
      -10
      /  \
     9    20        at 20: bend = 20+15+7 = 42 → best = 42
         /  \              return 20+15 = 35 (one arm)
        15   7      at -10: bend = -10+9+35 = 34 < 42
~~~

A path looks like `arm ∧ arm`: it goes up to one top node and down again.
`gain` = one arm (extendable), `bend` = the whole `∧` (final).

## Reshape and transfer

- **Wrong model:** one recursive answer = "best in subtree", reused by the
  parent.
- **Reshape:** split into what the **parent can use** (returned) vs what is
  **final** (recorded in shared state). The answer can be finalized at any node,
  so `best` lives outside the recursion (`nonlocal` / `self.`).
- **Neutral sentinel:** `0` for "gain I can add", `-inf` for "best seen so far".
  A good identity element removes branches (same move as `ok[0]` in LC 139 and
  the dummy head in LC 148).
- **Transfers to:** LC 543 (diameter: arm counts edges), 687 (longest univalue
  path: arm counts only equal-valued children), 2246 (n-ary tree, top-2 arms),
  1372, 968 (state per node, recorded vs returned).

## Next step

Rewrite with the clean `gain` form from memory, then LC 543 and 687 with the
same "return one arm, record the bend" skeleton.

## Evidence

Claude project chat "leetcoding", 2026-12-12. First attempt (single return
value) failed about half the tests; diagnosis with the `[1,2,null,3,4]`
counterexample, then hints (clamp, shared best, `0` for `None`). James's second
version passed on LeetCode. Linux, Python 3: it matched an all-pairs brute force
on 5,000 random trees (depth ≤ 5, values −8..8); the first attempt returned 10
on `[1,2,null,3,4]` (correct 9).
