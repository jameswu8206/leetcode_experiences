---
type: experience
status: historical
updated: 2026-12-10
problem: 142
difficulty: Medium
pattern: cycle detection; visited set of node identities (Floyd next)
result: solved-with-help
aliases: [LeetCode 142, linked list cycle II, detectCycle, cycle entry, visited set, node identity, Floyd tortoise and hare]
---
# LC 142: Linked List Cycle II

A cycle means reaching **the same object** again, not the same value. Track node
**identity** in a set; the first node seen twice is the cycle's entry.

## Problem and pattern

Return the node where the cycle begins, or `None` if there is no cycle. Values
can repeat. Follow-up: O(1) extra memory.

**Pattern: visited set** ("have I been here before?"). O(1)-space version:
Floyd's slow/fast pointers plus a reset to head.

## My approach

Walk the list; stop at `None` (no cycle) or at the first node already in the
set (the entry). After the loop, `node` is the answer in both cases.

~~~python
def detectCycle(self, head):
    seen = set()
    node = head
    while node is not None and node not in seen:
        seen.add(node)
        node = node.next
    return node
~~~

**Why the first repeat is the entry:** walking from head visits the tail, then
the cycle. Nothing points back into the tail, so tail nodes are never seen twice;
the first node revisited is where the cycle closes. O(n) time, O(n) space.
`ListNode` has no `__eq__`/`__hash__`, so the set hashes and compares by identity.

## Mistakes, in order

| # | What I did | Why it is wrong | Fix |
| --- | --- | --- | --- |
| 1 | Stored `node.val` | Values repeat: `3 → 1 → 3` (no cycle) reports a cycle | Store the node objects |
| 2 | Used a list for "seen" | `in` on a list is O(n) → O(n²) overall | `set` |
| 3 | `ring_head` moved in lockstep with `node`; `if/else` after the loop | `ring_head` was always `node`; after the loop `node` is always `None`, so the branch never returned | Drop both; `return node` |

## Mental model

~~~
head → a → b → [c → d → e]
                ↑_________|
visit a, b, c, d, e, then c again → c is the entry
~~~

## Reshape and transfer

- **Wrong model:** a node is its value.
- **Reshape:** a node is an object (a `ListNode*`); "seen before" = a set of
  identities. Put both stop conditions in the `while`; then the loop variable is
  the answer.
- **Transfers to:** LC 141 (same loop, return a bool), 160 (identity of shared
  tail), graph visited sets, LC 138 (copy with random pointers), LC 202 (happy
  number: cycle in a sequence of values, where value *is* identity).

## Next step

Floyd, O(1) space. Phase 1: `slow` 1 step, `fast` 2 steps until they meet
(or `fast` hits `None`). Phase 2: reset one pointer to head, move both 1 step;
they meet at the entry. Why: with tail length L, cycle length C and meeting
point x past the entry, `2(L + x) = L + x + kC`, so `L = kC − x`. Related: LC
287 (find the duplicate number, same two phases on an index graph).

## Evidence

Claude project chat "leetcoding", 2026-12-10. James pasted the value-list draft
and the set version (accepted). Linux, Python 3: the set version returned the
correct entry (by `is`) on 20,000 random lists (length 0–10, values 0–3, random
or no cycle); the value-based version reported a cycle on the acyclic `3 → 1 → 3`.
Floyd has not been written yet.
