---
type: experience
status: historical
updated: 2026-12-16
problem: 2
difficulty: Medium
pattern: digit-by-digit addition with carry; linked list build (dummy + tail)
result: solved-with-help
aliases: [LeetCode 2, add two numbers, addTwoNumbers, carry, dummy node, linked list build]
---
# LC 2: Add Two Numbers

The digit and the carry are two halves of **one** number: compute
`total = a + b + carry` once, then split it with `% 10` and `// 10`. Building a
linked list is not the same walk as reading one: **attach the node first, then
step**.

## Problem and pattern

Two numbers are stored as linked lists, lowest digit first. Return their sum in
the same form.

**Pattern: column addition.** Lowest digit first is already the order in which
carries move, so one forward pass is enough.

## My approach

Accepted version: add into a Python list while both lists have nodes, finish
whichever list is left, then build the result list behind a dummy head. A carry
that survives every loop becomes one last node. O(m+n) time and space.

~~~python
while node1 is not None and node2 is not None:
    remainder = (node1.val + node2.val + promote) % 10
    if node1.val + node2.val + promote >= 10:
        promote = 1
    else:
        promote = 0
    new.append(remainder)
    node1 = node1.next
    node2 = node2.next
# then the same carry logic again for the rest of node1, or the rest of node2

dummy = ListNode()
final = dummy
for i in new:
    final.next = ListNode(i)      # attach
    final = final.next            # then step
if promote:
    final.next = ListNode(1)
return dummy.next
~~~

## Mistakes, in order

| # | What I did | Why it is wrong | Fix |
| --- | --- | --- | --- |
| 1 | Built with `final.val = i; final = final.next` | A new node's `next` is `None`, so the cursor falls off after one digit and the next write crashes | `final.next = ListNode(i)`, then step |
| 2 | Returned `final`, the cursor | The cursor ends at the tail; the head is lost | Return `dummy.next` |
| 3 | Leftover loop appended `val + promote` with no `% 10` and no carry update | `[9,9] + [1]` gives a "digit" of 10 | Same digit and carry rule as the main loop |
| 4 | Ignored the carry after the last digit | `[5] + [5]` → `[0]`, correct `[0,1]` | Append a final `1` if `promote` |
| 5 | Digit used `promote`, but the carry check was `node1.val + node2.val >= 10` | Wrong only when two digits sum to 9 and a carry comes in: `[5,5] + [5,4]` → `[0,0]`, correct `[0,0,1]` | Put `promote` in the check too, or compute `total` once |

Syntax slips: `new.append=remainder` (a call needs parentheses) and
`node1 not None` (should be `is not None`).

## Mental model

| Reading a list | Building a list |
| --- | --- |
| The next node already exists | The next node does not exist yet |
| `cur = cur.next` | `tail.next = ListNode(x)`, then `tail = tail.next` |
| Stop at `None` | `dummy` stays put and remembers the start |

~~~text
dummy -> 7 -> 0 -> 8
  ^                ^
 stays           tail moves
~~~

## Reshape and transfer

- **Wrong model:** "both lists, then the leftovers", with digit and carry as
  separate calculations. The carry rule was written three times, and mistake 5
  survived in the copy I had not updated.
- **Reshape:** a missing digit is `0`, so every column is the same step:
  state = `carry`, update = `total = a + b + carry`, outputs = `total % 10` and
  `total // 10`. The leftover loops and the final carry become part of the loop
  condition.
- **Transfers to:** LC 67 (base 2) and 415 (strings) use the same padding and
  carry; 43 needs carries larger than 1; 21 uses the same dummy + tail build.

## Next step

Rewrite it as **one loop**: keep going while either list has a node **or** a
carry is left, and read a missing digit as `0`. Then drop the `new` list by
attaching each node directly. After that: LC 67, 415, 21; LC 445 (highest digit
first) asks what to do when the carry runs against the list direction.

## Evidence

Claude project chat "leetcoding", 2026-12-16. Three versions pasted; James
reported that the third one worked on LeetCode. Checked with Python 3: the counterexamples
above were reproduced, and the accepted logic matched integer addition on 20,000
random pairs. With mistake 5 still in, 1,767 of the same 20,000 pairs were wrong.

James has not written the one-loop version yet.
