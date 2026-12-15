---
type: experience
status: historical
updated: 2026-12-15
problem: 437
difficulty: Medium
pattern: Prefix sums on a tree path; dict of counts with enter/undo (backtracking)
result: solved-with-help
aliases: [LeetCode 437, path sum III, pathSum, prefix sum on tree, running sum, seen dict, enter recurse undo, backtracking, two sum on a path]
---
# LC 437: Path Sum III

Any downward path is the difference of two running sums from the root, so each
node only asks "how many ancestors had running sum `cur - target`?". The dict
must describe **only the current root-to-me path**, so every node undoes its own
entry when it leaves.

## Problem and pattern

Count downward paths (any start, any end below it) whose values sum to
`targetSum`. Values can be negative or zero.

**Pattern: Two Sum on prefix sums, along a tree path**, plus backtracking to
keep sibling branches apart.

## My approach

**Version 1, bottom-up lists.** `walkTree(node)` returns the sums of all paths
that **start at `node`**; matches are counted at every node, because the parent
adds its own value to the list and the original sums disappear. O(n · height).

~~~python
def walkTree(node):
    if node is None:
        return []
    below = walkTree(node.left) + walkTree(node.right)
    vals = [node.val]
    for i in below:
        vals.append(node.val + i)
    for i in vals:
        if i == targetSum:
            self.count += 1
    return vals
~~~

**Version 2, running sum + dict.** O(n) time, O(height) recursion stack.

~~~python
def pathSum(self, root, targetSum):
    self.count = 0
    seen = {0: 1}                      # the empty path

    def walk(node, cur):
        if node is None:
            return
        cur += node.val
        if cur - targetSum in seen:
            self.count += seen[cur - targetSum]
        if cur not in seen:
            seen[cur] = 1
        else:
            seen[cur] += 1
        walk(node.left, cur)
        walk(node.right, cur)
        seen[cur] -= 1                 # undo my own mark

    walk(root, 0)
    return self.count
~~~

## Mistakes, in order

| # | What I did | Why it is wrong | Fix |
| --- | --- | --- | --- |
| 1 | `while start:` with one pointer and one shared `val` list | One pointer cannot come back for the other child; the shared list mixes branches | Recursion, one call per node |
| 2 | `return 0` for `None`, a list elsewhere; non-leaf nodes left themselves out | No fixed contract, so the caller cannot combine results | Write "returns ___ for this node" first; `None` → `[]` |
| 3 | `node.val + below` (twice) | int + list is a `TypeError`; `+` is element-wise only in NumPy / MATLAB | Loop or comprehension over the list |
| 4 | `if targetSum in vals: count += 1`, then a **set** for the running sums | Both answer "does it exist?", not "how many?". Chain `5 → 3 → -3 → 5`, target 5: the last node has two partners | Count matches; dict `sum → count` |
| 5 | No undo after the two recursive calls | A sibling's sum looks like an ancestor's. `[1,2,7]`, target 5 → 1, correct 0 | Undo after both children |
| 6 | Undo with `del seen[cur]` | Also deletes an ancestor's equal sum. `[1,0,5]`, target 5 → 0, correct 1 | `seen[cur] -= 1`, the exact inverse of `+= 1` |

## Mental model

~~~
node:          10 →  5 →  3        path 5→3 = 18 - 10 = 8
running sum:   10   15   18
~~~

`seen` is a sign-in sheet for the path from the root to me. Enter: add one mark.
Leave: erase **my own** mark. Then each call hands `seen` back exactly as it
received it, so the right child starts with the same sheet as the left child.

`cur` needs no undo (an int, each call has its own); `seen` does (one dict shared
by all calls).

## Reshape and transfer

- **Wrong model:** collect every path's sum, or "`seen` = every sum visited so
  far".
- **Reshape:** path = difference of two running sums → look up one partner per
  node; `seen` = sums on the path from the root to me.
- **Invariant to check:** when a call returns, is every shared container the same
  as when it was entered? If not, an undo is missing.
- **Transfers to:** LC 560 (the same lookup on an array, no undo because there
  are no branches); LC 113, 46, 78 (enter / recurse / undo with `append` / `pop`);
  LC 112, 129 (pass a running value down).

## Next step

LC 560 without looking (same dict, one loop), then LC 113 for the undo with a
list.

## Evidence

Claude project chat "leetcoding", 2026-12-15. James reported that the final
version works. Linux, Python 3: both versions matched a brute force on 5,000
random trees (values −3..3); the no-undo and `del` versions returned the wrong
values shown above. On a 1,000-node chain: lists about 30 ms, dict about 0.6 ms.
