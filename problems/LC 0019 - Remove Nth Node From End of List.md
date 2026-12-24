---
type: experience
status: historical
updated: 2026-12-24
problem: 19
difficulty: Medium
pattern: linked list edit in place (dummy before head, stop on prev)
result: solved-with-help
aliases: [LeetCode 19, remove nth node from end, removeNthFromEnd, dummy node, fixed gap two pointers]
---
# LC 19: Remove Nth Node From End of List

To delete a node, stand on the node **before** it. Steps = target position − start
position, so moving the start (`head` → `dummy`) changes the count.

## Problem and pattern

Delete the n-th node from the end and return the head. **Pattern: edit an existing
list behind a dummy.** With length `L`, the target has index `L-n` and `prev` has
index `L-n-1`. The head has no `prev`, so `dummy = ListNode(0, head)` supplies one.

## My approach

Final version: count the nodes, walk from `dummy` to `prev`, rewire once. Two passes,
O(L) time, O(1) space. (The first correct version stored all values in a list just to
get the length, O(L) space.)

~~~python
node = head
count = 0
while node:
    count += 1
    node = node.next
dummy = ListNode(0, head)
node = dummy
i = 0
while i <= count - n:
    if i == count - n:             # node is prev
        node.next = node.next.next
    else:
        node = node.next
    i += 1
return dummy.next
~~~

Return `dummy.next`, not `head`: `head` still points to the old first node even when that
node was deleted (`[1,2]`, 2). The value stored in `dummy` never matters.

## Mistakes, in order

| # | What I did | Why it is wrong | Fix |
| --- | --- | --- | --- |
| 1 | Took `delete = ls[-n]`, then removed nodes with that **value** | Duplicates: `[1,2,3,2,4]`, 2 → `[1,3,4]` | Go by position |
| 2 | Rewired, then always stepped, under `while node.next` | Deleting the tail makes `node` `None` → crash on `[1,2]`, 1 | Fixed step count, rewire once |
| 3 | Started at `head`, returned `head` | The head can never be deleted: `[1,2]`, 2 → `[1,2]` | Dummy, return `dummy.next` |
| 4 | `L-n` steps from `head` | Lands on the target, not `prev`: `[1,2,3,4,5]`, 2 → `[1,2,3,4]` | `L-n-1` from `head` |
| 5 | `dummy = ListNode()` unattached, `new = ListNode(..); new = new.next` | Only rebinds names, links nothing → always `None` | `ListNode(0, head)`, no copying |
| 6 | Moved the start to `dummy` but kept `L-n-1` | One short: `[1,2,3,4,5]`, 2 → `[1,2,4,5]` | `L-n` from `dummy` |

## Mental model

~~~
dummy -> 1 -> 2 -> 3 -> 4 -> 5      n = 2, L = 5
 -1      0    1    2    3    4
                   ^prev ^target    steps from dummy = 2 - (-1) = 3 = L-n
~~~

Two uses of a dummy:

| Job | Setup | Move |
| --- | --- | --- |
| Edit an existing list (19, 203, 24) | `dummy = ListNode(0, head)` | walk to `prev`, rewire |
| Build a result list (2, 21, 23) | `dummy = ListNode()`, `tail = dummy` | `tail.next = node; tail = tail.next` |

## Reshape and transfer

- **Wrong model:** "find the node with value X", then "dummy starts a copy of the list".
- **Reshape:** "reach `prev` by position, rewire once". Deleting the head becomes the
  0-step case instead of a special case.
- **Transfers to:** LC 203, 24, 82, 92: any edit where the head itself may change.

## Next step

One pass (not done yet): `fast` and `slow` both start on `dummy`. How far apart must they
be so that `slow` is on `prev` when `fast` is on the last node? Then LC 876 and 203.

## Evidence

Claude project chat "leetcoding", 2026-12-24. Six pasted versions; the causes of 1–6
were pointed out with traces, and the fixes came from hints, a skeleton with blanks, and
for 6 the exact count. The last version replaced the
list with a counter. Both correct versions were checked with Python 3 against deleting
index `L-n` from a Python list: all 6,015 cases with length 1–6, values 0–2 and every
valid `n`. No LeetCode verdict was reported in the chat.
