---
type: experience
status: historical
updated: 2026-12-23
problem: 23
difficulty: Hard
pattern: k-way merge; balanced pairwise merge (dummy + tail)
result: solved-with-help
aliases: [LeetCode 23, merge k sorted lists, mergeKLists, mergeTwo, k-way merge, divide and conquer, dummy node, rechain vs copy]
---
# LC 23: Merge k Sorted Lists

"Merge k" is **"merge 2" plus a good order to do it in**. Building a linked list is
one move repeated: **link, then advance**. Nodes are not filled or copied; their
arrows are redirected.

## Problem and pattern

Merge k sorted linked lists into one sorted list. The input is a Python list of
**heads**; an empty or used-up list is `None`.

**Pattern: k-way merge.** Each list is sorted, so its head is its minimum, and the
smallest head is the smallest of all remaining nodes.

## My approach

**Version 1 (accepted, slow): scan all heads.** Pick the smallest head, link it,
advance that list, stop when the scan finds nothing. O(N·k) time, O(1) extra space.

~~~python
dummy = ListNode()
node = dummy
while lists:                                  # only guards []; the break ends the loop
    smallest = float('inf')
    smallest_idx = None                       # reset every pass
    for i in range(len(lists)):
        if lists[i] is None:
            continue
        if lists[i].val < smallest:
            smallest = lists[i].val
            smallest_idx = i
    if smallest == float('inf'):
        break
    node.next = lists[smallest_idx]                 # link
    lists[smallest_idx] = lists[smallest_idx].next  # advance the input
    node = node.next                                # advance the tail
return dummy.next
~~~

**Version 2: merge in pairs, no imports.** Each round halves the number of lists
(about log₂ k rounds) and touches at most N nodes: O(N log k) time, O(k) space for
`merged`. Merging one list at a time instead would walk the early nodes again in
every merge, back to O(N·k).

~~~python
def mergeTwo(head1, head2):                   # = LC 21
    dummy = ListNode()
    node = dummy
    while head1 and head2:
        if head1.val < head2.val:
            node.next = head1
            head1 = head1.next
            node = node.next
        elif head1.val > head2.val:
            node.next = head2
            head2 = head2.next
            node = node.next
        else:                                 # tie: link both, advance after EACH link
            node.next = head1
            head1 = head1.next
            node = node.next
            node.next = head2
            head2 = head2.next
            node = node.next
    if not head1:
        node.next = head2                     # one link brings the whole rest
    else:
        node.next = head1
    return dummy.next

if not lists:
    return None
while len(lists) > 1:
    merged = []
    for i in range(0, len(lists), 2):
        if i + 1 >= len(lists):
            merged.append(lists[i])           # odd one out
        else:
            merged.append(mergeTwo(lists[i], lists[i + 1]))
    lists = merged
return lists[0]
~~~

Simplification: `<=` sends ties to one side, so the third branch disappears and the
shared `node = node.next` moves below the `if`. The tail is `node.next = head1 or head2`.

## Mistakes, in order

| # | What I did | Why it is wrong | Fix |
| --- | --- | --- | --- |
| 1 | `node.val = smallest`, never linking | Overwrites one node; no chain is built | `node.next = chosen; node = node.next` |
| 2 | `while(lists)` as the stop, `lists[i].val` without a check | A used-up list becomes `None` but keeps its slot: `[None, None]` is truthy, then `None.val` crashes | Skip `None`; stop when a scan finds nothing |
| 3 | `return dummy` | Includes the placeholder | `return dummy.next` |
| 4 | `lists[i][0].val` | LeetCode prints `[[1,4,5],...]`, but `lists[i]` already **is** the head | `lists[i].val` |
| 5 | `node = node.next` without linking first | `node.next` is `None`, so `node` becomes `None` | Link, then advance |
| 6 | Nested `mergeTwo` defined after the loop that calls it | A nested `def` runs in order like an assignment → `UnboundLocalError` | Define it first |
| 7 | Tie branch linked twice without advancing | The second link overwrites the first: `[1]` + `[1]` → `[1]` | Advance after each link, or use `<=` |
| 8 | No return, then `return lists` | `None`, then a Python list `[head]` instead of a node | `return lists[0]` |

## Mental model

| Statement | What it changes |
| --- | --- |
| `node.val = x` | the contents of a node |
| `node.next = x` | the chain (an arrow) |
| `node = x` | only where my finger points |

- `ListNode()` is **not** `None`: it is a real node with `val = 0` and an empty arrow.
  `None` has no `.val` or `.next` to set.
- `node` = tail of the output; `lists[i]` = first unused node of list i; `dummy` never moves.
- The linked node still points at its old neighbour. That is fine: the next link
  overwrites the arrow, and the last node already ends in `None`.
- Link **before** advancing the input. The other order loses the chosen node.
- `ListNode(head.val)` (copy) also works but costs O(N) new nodes; relinking reuses
  them and modifies the input lists.

## Reshape and transfer

- **Wrong model:** a linked list is a container to fill with values, and used-up
  lists disappear from `lists`.
- **Reshape:** state = output tail + one current head per list. Update = link the
  smallest, then advance. For k lists, solve k = 2 and combine in balanced pairs.
- **Question to ask:** "what exactly does this variable point to right now, a list
  of heads or a head?"
- **Transfers to:** LC 21 (`mergeTwo` alone), 148 in node form (same `mergeTwo`),
  88 and 977 (two sorted sources), 378 and 373 (k sorted sources with a heap).

## Next step

1. Rewrite `mergeTwo` from a blank page with `<=` (LC 21).
2. Heap version: only **one** head changes per pick, so do not rescan the others.
   Invariant: the heap holds exactly one node per list that is not used up. Trap: on
   equal values the tuple compares the nodes, and `ListNode` has no `<`. What can sit
   between them?
3. LC 876, then 148 in node form.

## Evidence

Claude project chat "leetcoding", 2026-12-23. James reported version 1 as working but
slow. He pasted the final version 2 but did not state its LeetCode result. Checked on Linux with
Python 3: both versions matched `sorted()` on 20,000 random inputs (0–7 lists, length
0–6, duplicates, empty lists), and mistake 7 was reproduced (`[1]` + `[1]` → `[1]`).
With k = 10⁴ one-node lists: scan 3.96 s, pairwise 0.008 s.

The `<=` simplification was suggested in review; James has not submitted it. The heap version has not been written yet.
