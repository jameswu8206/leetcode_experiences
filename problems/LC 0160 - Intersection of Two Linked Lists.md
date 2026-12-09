---
type: experience
status: historical
updated: 2026-12-03
problem: 160
difficulty: Easy
pattern: linked list, shared tail
result: solved
aliases: [LeetCode 160, intersection of two linked lists, getIntersectionNode, node identity vs value, Python reference vs pointer]
---
# LC 160: Intersection of Two Linked Lists

The idea was right from the start; the bugs were about **what a Python variable
is**. A variable holding a node is a reference to one object, like `ListNode*`
in C, so "same node" means `a is b`, not equal values. Most remaining mistakes
were C habits carried into Python.

## Problem and pattern

Given the heads of two singly linked lists, return the node where they join, or
`None` if they never join. Lists must not be modified.

**Pattern:** two lists that intersect share the **whole tail** from the join
node to the end (a node has only one `next`, so once they meet they cannot split
again). Only the prefixes before the join can differ in length.

~~~text
A:      a1 → a2 ↘
                  c1 → c2 → c3 → None      ← shared tail (same node objects)
B: b1 → b2 → b3 ↗
~~~

## My approach

Store the nodes of each list in an array, then walk both arrays **backward**
while the nodes are the same object. The last match found going backward is the
first shared node, i.e. the intersection.

Why it works: the shared tail lines up at the **end** of both arrays, whatever
the prefix lengths. Walking from the end compares tail-to-tail, so no length
alignment is needed. Time O(m+n), extra memory O(m+n).

Corrected version (reconstructed from the session, re-run on LeetCode's example 1,
a no-intersection case, and a fully shared list):

~~~python
def getIntersectionNode(headA, headB):
    a, b = [], []
    node = headA
    while node is not None:           # visit every node, including the last
        a.append(node)
        node = node.next
    node = headB
    while node is not None:
        b.append(node)
        node = node.next

    i, j = len(a) - 1, len(b) - 1
    ans = None
    while i >= 0 and j >= 0 and a[i] is b[j]:   # bounds first, then compare identity
        ans = a[i]
        i -= 1
        j -= 1
    return ans                        # the node itself, not its value
~~~

## Mistakes, in order

| # | What I did | Why it is wrong | Fix |
| --- | --- | --- | --- |
| 1 | Compared `node.val` | Two different nodes can hold equal values. In LeetCode example 1 both lists contain a `1` before the join, but those are separate nodes; the answer is the shared `8` node. | Compare the objects: `a[i] is b[j]` |
| 2 | `while head.next != None` | Stops when `head` is the last node, so the last node is never stored. That last node is exactly where the backward walk starts. | `while head is not None` |
| 3 | C-style syntax (`&&`, `null`/`NULL`, braces) | Python uses `and`, `None`, and indentation. | Write Python idioms; `is None` / `is not None` for None checks |
| 4 | Checked the index bound **after** indexing | In Python `arr[-1]` is the last element, not an error. Once `i` goes below 0 the loop silently compares the wrong pair instead of stopping. | Put `i >= 0 and j >= 0` before `a[i] is b[j]`; `and` short-circuits so the index is never read |
| 5 | Printed / returned a value | The signature returns a `ListNode` (or `None`). The judge checks the node. | `return ans` where `ans` is the node |

## Mental model

- **A variable is a reference** to a node object. `node = node.next` copies a
  reference, like `p = p->next` in C. `is` on two nodes asks "same address?";
  `==` on plain objects without `__eq__` also falls back to identity, but `is`
  states the intent.
- **`head.next` is a stored pointer field, not pointer arithmetic.** There is no
  `p + 1` for list nodes, because nodes are not contiguous like an array. You
  cannot jump ahead; you can only walk link by link. That is why getting the k-th
  node costs O(k).
- **Copying the nodes into an array buys random access** (and therefore the
  backward walk) at the price of O(m+n) memory. That trade is valid, and in a
  timed OA it is a fine first submission.

## Next step

Try the O(1)-space versions without looking at a solution:

1. **Length alignment:** count `lenA` and `lenB`, advance the longer list by
   `|lenA − lenB|`, then step both together until `pA is pB` (or both are `None`).
   Why: after the advance, both pointers are the same distance from the end, so
   they reach the shared tail at the same step.
2. **Switch trick:** walk `pA` through A then B, and `pB` through B then A. Both
   travel `lenA + lenB` steps in total, so they meet at the join node, or both
   reach `None` together if there is no join. Ask yourself why they cannot loop forever.

Then a related problem: LC 141 / 142 (linked list cycle), the same "two pointers
on a list" family.

## Reuse this lesson

On any linked-list or tree problem: decide whether the question is about **the
same node** or **an equal value**, and write the traversal condition as "while
the current node exists". Background:
[linked-list traversal and reversal](https://github.com/jameswu8206/Brain-wiki-james/blob/main/Concepts/Scientific%20Computing%20and%20Software/C%20Algorithm%20Patterns%20and%20Data%20Structures.md#linked-list-traversal-and-reversal),
[C pointers and arrays](https://github.com/jameswu8206/Brain-wiki-james/blob/main/Concepts/Scientific%20Computing%20and%20Software/C%20Pointers%2C%20Arrays%2C%20Strings%2C%20and%20Lifetime.md#arrays-and-pointers).
Section index: [README](../README.md).

## Evidence

Claude project chat "leetcoding", 2026-12-03; the mistake order is as summarized
from that session, not from a saved submission. James's exact code and LeetCode
submission result were not available; the code above is a corrected
reconstruction of his approach. It was run on Linux (Python 3) against LeetCode
example 1 (built with distinct `1` nodes before the shared `8`), a
no-intersection case, and a fully shared list; all returned the expected node.
The two O(1) approaches are described, not yet implemented or tested by James.
