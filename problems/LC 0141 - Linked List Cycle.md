---
type: experience
status: historical
updated: 2026-12-10
problem: 141
difficulty: Easy
pattern: cycle detection; visited set of node identities (Floyd next)
result: solved
aliases: [LeetCode 141, linked list cycle, hasCycle, visited set, Floyd tortoise and hare]
---
# LC 141: Linked List Cycle

Same loop as [LC 142](LC%200142%20-%20Linked%20List%20Cycle%20II.md), but the
answer is a **bool**: return `node is not None`, not the node.

## Problem and pattern

Return whether the list has a cycle. Follow-up: O(1) memory.

**Pattern:** visited set of node identities; O(1) version is Floyd phase 1 only.

## My approach

~~~python
def hasCycle(self, head):
    seen = set()
    node = head
    while node is not None and node not in seen:
        seen.add(node)
        node = node.next
    return node is not None
~~~

O(n) time, O(n) space.

## Mistakes, in order

| # | What I did | Why it is wrong | Fix |
| --- | --- | --- | --- |
| 1 | Copied `return node` from 142 | Signature asks for `bool`; a node/`None` is only truthy/falsy | `return node is not None` |

## Mental model

**Why 141 is Easy and 142 is Medium:** with a set they are the same. The rating
comes from the O(1)-space solution: detection only needs slow/fast to meet
(runners on a circular track); finding the **entry** needs phase 2 and the
`L = kC − x` argument (see 142).

## Reshape and transfer

Before returning, reread the signature: same loop, different question → different
return expression. Transfers to every "detect vs locate" pair (141/142, 160).

## Next step

Floyd phase 1: `slow, fast = head, head`; loop while `fast and fast.next`; meet →
`True`. Then phase 2 for 142.

## Evidence

Claude project chat "leetcoding", 2026-12-10. James pasted the version returning
`node`. Linux, Python 3: the `node is not None` version matched the expected
result on 20,000 random lists with and without cycles.
