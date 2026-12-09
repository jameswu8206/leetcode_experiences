---
type: experience
status: historical
updated: 2026-12-07
problem: 206
difficulty: Easy
pattern: linked list, in-place pointer reversal
result: solved-with-help
aliases: [LeetCode 206, reverse linked list, reverseList, prev cur next, save next before overwrite, aliasing through shared node]
---
# LC 206: Reverse Linked List

A linked list is not a container. It is **only the chain of `.next` arrows**, so
reversing it means **flipping the arrows**, not reordering anything. The one rule
that makes the in-place version work is: **before overwriting `X.next`, make sure
another variable already holds the old `X.next`.**

## Problem and pattern

Given `head` of a singly linked list, return the head of the reversed list.

**Pattern:** in-place pointer rewiring with three references: `prev` (head of the
reversed part), the current node, and the saved rest of the list. The judge
starts at the node you return and follows `.next` until `None`, so what counts is
the arrows inside the nodes, not any Python list you build.

~~~text
before:  head → [1] → [2] → [3] → None
after:   None ← [1] ← [2] ← [3] ← new head
~~~

## My approach

Final version (my own ordering, with `head` used as the "saved next" pointer):

~~~python
def reverseList(head):
    prev = None
    while head is not None:
        cur = head          # take the front node of the remaining part
        head = head.next    # save the rest FIRST
        cur.next = prev     # now flipping the arrow is safe
        prev = cur          # cur becomes the front of the reversed part
    return prev
~~~

Why it is correct: think of **two lists**. Each loop moves one node from the
front of the *remaining* list (`head`) to the front of the *reversed* list (`prev`).

~~~text
start:   reversed = None          remaining = 1 → 2 → 3
step 1:  reversed = 1             remaining = 2 → 3
step 2:  reversed = 2 → 1         remaining = 3
step 3:  reversed = 3 → 2 → 1     remaining = None   → return prev
~~~

Invariant: the processed prefix is reversed and reachable from `prev`; the
unprocessed suffix is still intact and reachable from `head`. Time O(n), extra
space O(1); the empty list returns `None` because the loop never runs.

The textbook spelling is the same idea with an explicit `nxt`:
`nxt = cur.next; cur.next = prev; prev = cur; cur = nxt`.

## Mistakes, in order

| # | What I did | Why it is wrong | Fix |
| --- | --- | --- | --- |
| 1 | Collected the nodes into a Python list, built a reversed Python list, and returned it | The signature returns a `ListNode`. Reordering a Python list also changes nothing inside the nodes: their `.next` arrows still point forward, so even returning `rev[0]` gives just `[3]`. | Rewire the arrows: `ls[i].next = ls[i-1]` for `i` from the end down to 1, then `ls[0].next = None` (otherwise `1 ↔ 2` forms a cycle), return `ls[-1]`. Valid at O(n) extra space |
| 2 | `cur = head` before the loop; in the loop `cur.next = prev` **then** `head = head.next` | On the first pass `cur` and `head` are the **same node**. `cur.next = prev` overwrites node 1's only `.next` field, so `head.next` then reads `None`: node 2 is lost and the result is `[1]`. | Move `head = head.next` **before** `cur.next = prev` (the final version above) |

## Mental model

- **Two names, one node, one `.next` field.** `cur = head` copies a reference,
  not the node. Assigning to the *variable* (`cur = x`) moves only that name;
  assigning to the *attribute* (`cur.next = x`) changes the shared object, and
  every name pointing at it sees the change. `head` itself still points to node 1;
  it is `head.next` that becomes `None`.
- **What matters is reading `.next` before overwriting it, not which line moves
  last.** In the `nxt` version `cur = nxt` is the last line and that is fine,
  because `nxt` was saved first.
- Self-check for any rewiring code: for each `X.next = ...`, does a later line
  read `X.next` (possibly through another name)? If yes, it gets the new value.

Background: [linked-list traversal and reversal](https://github.com/jameswu8206/Brain-wiki-james/blob/main/Concepts/Scientific%20Computing%20and%20Software/C%20Algorithm%20Patterns%20and%20Data%20Structures.md#linked-list-traversal-and-reversal)
(same invariant in C), and Python references vs `ListNode*` in
[LC 160](LC%200160%20-%20Intersection%20of%20Two%20Linked%20Lists.md#mental-model).

## Next step

- **Recursive version** (hint only): `reverseList(head.next)` returns the new head
  of the reversed rest. After that call, `head.next` still points to the node
  that is now the *tail* of the reversed rest. Make that node point back to
  `head`, then cut `head.next`. Base case: empty list or single node. Costs O(n) call stack.
- Same rewiring rule on harder problems: LC 92 (reverse between positions m and n),
  LC 24 (swap pairs), LC 25 (reverse in k-groups), LC 234 (palindrome list: reverse
  the second half), LC 143 (reorder list).

## Evidence

Claude project chat "leetcoding", 2026-12-07. James's attempts 1 and 2 and the
final code are from the chat. All three, plus the corrected list-based version,
were re-run on Linux (Python 3) on `[]`, `[1]`, `[1,2]`, `[1,2,3,4,5]`: the
final code and the list fix return the reversed list; attempt 2 returns `[1]`
for every non-empty input of length ≥ 2, as traced. LeetCode submission result
was not seen.
