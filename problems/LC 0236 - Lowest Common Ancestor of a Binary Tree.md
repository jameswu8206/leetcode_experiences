---
type: experience
status: historical
updated: 2026-12-03
problem: 236
difficulty: Medium
pattern: tree recursion with backtracking, shared prefix of two paths; post-order recurse-then-combine
result: solved
aliases: [LeetCode 236, post-order recursion, recurse then combine, lowest common ancestor, LCA, root-to-node path, recursion backtracking, append pop path]
---
# LC 236: Lowest Common Ancestor of a Binary Tree

The idea (find both root-to-node paths, keep the last shared node) was James's own
and correct from the start. What was missing was **how to search a whole tree**:
a tree has no index, so you cannot loop over it. You call the same function on
each child, and the call stack remembers the way back. A second, one-pass method
followed: let each call **report upward** what it found, and decide at the parent.

## Problem and pattern

Given a binary tree and two nodes `p`, `q` in it, return their lowest common
ancestor: the deepest node that has both as descendants (a node counts as its own
descendant).

**Pattern:** recursion with backtracking to build a root-to-target path, then the
**shared prefix** of two paths. Same shape as [LC 160](LC%200160%20-%20Intersection%20of%20Two%20Linked%20Lists.md):
there the lists share a tail, here the paths share a head.

~~~text
LeetCode example tree               p = 7, q = 4
            3
          /   \                     path_p: 3 → 5 → 2 → 7
         5     1                    path_q: 3 → 5 → 2 → 4
        / \   / \                                   ↑
       6   2 0   8                    last shared stop = 2 → LCA
          / \
         7   4
~~~

## Method 1: two root-to-node paths

1. `find(node, target, path)` walks depth-first. It **appends** `node` on the way
   down; returns `True` if `node is target` or if the left or right call returns
   `True`; otherwise it **pops** `node` (this branch was a dead end) and returns `False`.
2. Run it for `p` and for `q`, giving two root-to-target lists.
3. Walk both lists from index 0 while the nodes match; the last match is the LCA.

Why it works: every ancestor of a node is on its root path, so common ancestors
are exactly the shared prefix, and the deepest one is the last element of that
prefix. If `p` is an ancestor of `q`, `path_p` is a prefix of `path_q`; the
`index < len(path_p)` check stops the walk at `p`, which is the right answer.

Complexity: O(n) time (each `find` visits every node at most once), O(h) extra
space for the path and the recursion stack, where h is the tree height (h = n for
a chain-shaped tree).

Accepted code (James's, unchanged apart from the docstring position):

~~~python
class Solution(object):
    def lowestCommonAncestor(self, root, p, q):
        def find(node, target, path):
            if node is None:
                return False
            path.append(node)
            if node is target:
                return True
            if find(node.left, target, path):
                return True
            elif find(node.right, target, path):
                return True
            else:
                path.pop()
                return False

        path_p, path_q = [], []
        ancestor = None
        find(root, p, path_p)
        find(root, q, path_q)
        index = 0
        while index < len(path_p) and index < len(path_q) and path_p[index] == path_q[index]:
            ancestor = path_p[index]
            index += 1
        return ancestor
~~~

`path_p[index] == path_q[index]` works because `TreeNode` defines no `__eq__`, so
`==` falls back to identity; `is` would state the intent (see LC 160).

## How `find` builds the path (trace for target 4)

~~~text
call             path after the step     returns
find(3)          [3]                      … waits on children
 find(5)         [3,5]                    … waits
  find(6)        [3,5,6]
   find(None)                             False
   find(None)                             False
  pop 6          [3,5]                    False   ← dead end, undo
  find(2)        [3,5,2]                  … waits
   find(7)       [3,5,2,7] → pop 7 → [3,5,2]      False
   find(4)       [3,5,2,4]                True    ← found, nobody pops
  2 gets True                             True
 5 gets True                              True
3 gets True                               True    path = [3,5,2,4]
~~~

Picture a person walking the tree holding a string: each step down ties a knot
(`append`); at a dead end they walk back up and untie it (`pop`). When they reach
the target they stop, and the knots on the string are exactly the route from the root.

## Mistakes on method 1, in order

| # | What I did | Why it is wrong | Fix |
| --- | --- | --- | --- |
| 1 | Treated the tree like an array (`root[0]`, `node[index]`) in a loop that never advanced | A tree node has no index; its only "next" are `.left` and `.right`. Nothing in the loop moved to a new node. | Move by following child links, which for a whole tree means recursion |
| 2 | First `find_path` checked only `node.left` / `node.right` and never recursed | Belief that one call can only see one layer below. True for one call, but that call can call itself on each child, and so on to the leaves. | `find(node.left, ...)` and `find(node.right, ...)` inside `find` |
| 3 | Extra `path.append(node.left)` in the success branches | The child already appended itself when its own call started. This duplicated nodes, and appended `left` even when the right branch succeeded. | Each call appends only its own `node`; success just returns `True` |
| 4 | Helper name mismatch (`find` vs `find_path`); missing `self` on a class method | Python looks names up at call time, so the wrong name raises `NameError`; a method defined on the class needs `self`. | Define the helper nested inside the method (no `self` needed) and use one name |
| 5 | `for i in root` | A `TreeNode` is not iterable; there is no built-in "every node" loop. | Recursion (or an explicit stack/queue) to visit nodes |

## Method 2: one-pass post-order recursion

Each call answers one question about **its own subtree**: "which node do I report
upward?" It reports `p` or `q` if it is one, the LCA if both were found below it,
or `None` if neither is in its subtree. The decision happens **on the way back up**
(after both children answer), which is why it is called post-order.

~~~python
class Solution(object):
    def lowestCommonAncestor(self, root, p, q):
        def lca(node, p, q):
            if node is None or node is p or node is q:   # base case
                return node
            left = lca(node.left, p, q)
            right = lca(node.right, p, q)
            if left is not None and right is not None:   # p and q split here
                return node
            if left is None and right is None:           # neither below me
                return None
            if left is None:                             # pass up what I found
                return right
            if right is None:
                return left
        return lca(root, p, q)
~~~

The last four cases can be shortened to `return node if left and right else (left or right)`;
the long form shows each case.

Trace for p = 7, q = 4 (values reported upward, read bottom-up):

~~~text
            3   ← left=2, right=None  → reports 2   (answer)
          /   \
         5     1   ← 0 and 8 report None → reports None
  left=None,right=2 → reports 2
        / \
       6   2   ← left=7, right=4: BOTH non-None → reports itself (the LCA)
       ↑  / \
    None 7   4  ← base case: node is p / node is q → reports itself
~~~

**p is an ancestor of q** (for example p = 5, q = 4): the base case returns `5`
as soon as the walk reaches it, without looking below. Nothing else on the other
side reports anything, so `5` travels up to the root and is the answer. This is
correct because the problem guarantees both nodes exist in the tree.

### The three cases (James's summary)

| Case | Condition at this node | Report upward | Meaning |
| --- | --- | --- | --- |
| 0 | `node` is `None`, `p` or `q` | `node` | Base case. Also covers "a target is itself the answer" |
| 1 | Not both sides non-`None` | Whichever side is non-`None` (or `None`) | Pass up a found target, or nothing |
| 2 | Both `left` and `right` are non-`None` | `node` | p and q came from different sides: this node is the LCA |

Conceptual slips while getting here, and the corrections:

- Said "both `None`" when meaning "both **non**-`None`" for case 2. Read the
  condition aloud as "both sides found something".
- Pictured the search going **upward**. The calls go **down** to the leaves; only the
  return values travel up.
- Thought the value returned below the split was already the LCA. Until two sides
  meet, what travels up is just **a found target** (p or q). It becomes the answer
  only when case 2 fires, or when it reaches the root untouched (p ancestor of q).

Edge cases (checked on the example tree):

| Case | Result | Why |
| --- | --- | --- |
| p is an ancestor of q (5, 4) | 5 | Case 0 stops at 5; nothing comes from the other side |
| p is the root (3, 4) | 3 | Case 0 at the very first call |
| p == q (7, 7) | 7 | Case 0 at the first hit |
| Split at the root (5, 1) | 3 | Case 2 at the root |
| q not in the tree | **Wrong**: returns p | Case 0 assumes the other target is below or elsewhere. LeetCode guarantees both exist; if not guaranteed, count both finds explicitly |

### Mistakes on method 2, in order

| # | What I did | Why it is wrong | Fix |
| --- | --- | --- | --- |
| 1 | Tried to detect "p and q are my direct children" with `node.left is p` | Only sees one level, the same trap as the first `find_path`. p and q can be many levels down. | Let the children's recursive calls report what they found |
| 2 | Used `left` / `right` without assigning them | The child results only exist if you store the return values. | `left = lca(node.left, p, q)`, same for right |
| 3 | The end of the function handled only the both-`None` case | Python returns `None` when a function falls off the end, so the one-side cases silently reported nothing. | Cover all four cases: both, neither, only left, only right |
| 4 | `for i in root` to start | A tree is not iterable, and nothing needs a loop: one call on the root covers the whole tree. | `return lca(root, p, q)` |
| 5 | Dropped the base case in a later version | Without `node is None` the code reads `None.left` (crash); without `node is p or node is q` it never stops at the target. | Base case first, always: stop on `None` or on a target |

### Method 1 vs method 2

| | Method 1: two paths | Method 2: post-order report |
| --- | --- | --- |
| Passes over the tree | 2 (one `find` per target) + path compare | 1 |
| Extra state | Two path lists, append/pop backtracking | None; only return values |
| Where the decision happens | After both searches, by comparing lists | At the parent, on the way back up |
| Time / space | O(n) / O(h) | O(n) / O(h) (recursion stack) |
| When to prefer | You also need the actual route (e.g. print the path) | You only need the answer node; shorter code |

### Transferable pattern: recurse into children, then combine at the parent

Method 2 is the general **post-order** template: get an answer from each child,
then combine them at the current node. The same shape solves:

- **LC 104 Maximum Depth:** `1 + max(left, right)`.
- **LC 543 Diameter:** return the depth upward, but at each node also update a
  best value with `left + right`.
- **LC 124 Binary Tree Maximum Path Sum:** same as 543 with sums, and drop
  negative children (`max(0, child)`).

The design step is always: *what should one call return about its subtree, so
that the parent can finish the job from two child answers?*

## Mental model

- **Each recursive call is the same function on a smaller tree** (the subtree at
  that child). Trust it to answer for its subtree; you only combine the answers.
- **The call stack is the memory of where you are.** When a child call returns,
  execution resumes in the parent exactly where it left off, so you never need to
  store "go back up" yourself.
- **Append on the way down, pop on the way back up if the branch failed.** A
  `True` propagates up and nobody pops, so the path ends as root → target.
- **LCA = the last shared stop before the two paths split.** If one node is on
  the other's path, the shorter path runs out first and its last node is the LCA.
- **Method 2 view:** each call reports "what did I find in my subtree". No path
  lists, no pop: the information flows up through return values, and the first
  node that receives a report from **both** sides is the LCA.

## Next step

1. **BST variant, LC 235:** in a binary search tree, compare values. If both `p` and
   `q` are smaller than `node.val`, go left; if both are larger, go right; otherwise
   `node` is the split point. O(h) time, and it can be a plain loop.
2. **Practise the post-order template** on LC 104, then LC 543. For each, first write
   one sentence: "a call returns ___ about its subtree".

## Reuse this lesson

Whenever a problem says "tree", the default way to visit nodes is a recursive
function with a base case on `None`. If you need the route and not just a yes/no,
use append-before-recurse and pop-on-failure. Background on how recursion and the
call stack work: [recursion](https://github.com/jameswu8206/Brain-wiki-james/blob/main/Concepts/Scientific%20Computing%20and%20Software/C%20Algorithm%20Patterns%20and%20Data%20Structures.md#recursion-and-euclidean-gcd)
and the depth-first call tree in [merge sort](https://github.com/jameswu8206/Brain-wiki-james/blob/main/Concepts/Scientific%20Computing%20and%20Software/C%20Algorithm%20Patterns%20and%20Data%20Structures.md#merge-sort-recursive-windows-and-the-three-pointer-merge).
Section index: [README](../README.md).

## Evidence

Claude project chat "leetcoding", 2026-12-03. James reported the final code as
accepted on LeetCode; the mistake order is as summarized from that session.
The final code was re-run on Linux (Python 3) on LeetCode's example tree
`[3,5,1,6,2,0,8,null,null,7,4]` for (5,1)→3, (5,4)→5, (7,4)→2, (6,4)→5; all
correct. Method 2 (one-pass, James's code from the same day) was re-run on the
same tree for (5,1), (5,4), (7,4), (6,4), (3,8) and matched method 1 on all five. Edge cases p == q, p = root and a missing q were also run (missing q returns p, as stated).
The BST version and the LC 104/543/124 transfers are described, not yet done.
