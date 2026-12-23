---
type: experience
status: historical
updated: 2026-12-23
problem: 21
difficulty: Easy
pattern: merge two sorted sources (dummy + tail)
result: solved
aliases: [LeetCode 21, merge two sorted lists, mergeTwoLists, mergeTwo, dummy node, link then advance]
---
# LC 21: Merge Two Sorted Lists

The building block of [LC 23](LC%200023%20-%20Merge%20k%20Sorted%20Lists.md) and of
merge sort on a list: compare the two heads, **link, then advance**, attach the rest.

## Problem and pattern

Merge two sorted linked lists by relinking their nodes. The smaller of the two heads
is the smallest node left, so one comparison decides each step.

## My approach

Solved in one shot, the same evening as LC 23. O(m+n) time, O(1) extra space.

~~~python
dummy = ListNode()
node = dummy
while list1 and list2:
    if list1.val < list2.val:
        node.next = list1
        node = node.next
        list1 = list1.next
    elif list1.val > list2.val:
        node.next = list2
        node = node.next
        list2 = list2.next
    else:
        node.next = list1
        node = node.next
        list1 = list1.next        # must happen before the next link
        node.next = list2
        node = node.next
        list2 = list2.next
if not list1:
    node.next = list2
else:
    node.next = list1
return dummy.next
~~~

## Mental model

In the tie branch `node` and `list1` are the same node for a moment. `node.next = list2`
overwrites that node's arrow, so `list1` has to move on **first**, or the rest of list 1
is lost. This is the LC 206 rule: save the old arrow before overwriting it.

## Reshape and transfer

- The tie needs no branch of its own: with `<=`, one node is taken now and the other on
  a later pass. The shared `node = node.next` then sits once below the `if`.
- **Transfers to:** LC 148 in node form (split + this merge), 23, 88 and 977 (two
  pointers on sorted arrays).

## Next step

Rewrite after a gap, in the two-branch form with `node.next = list1 or list2`. Then
LC 876 and LC 148 in node form.

## Evidence

Claude project chat "leetcoding", 2026-12-23. James pasted the code as a one-shot
solution, without hints on this problem but right after the LC 23 session, where the
same helper was reviewed. Checked on Linux with Python 3: it and the two-branch form
matched `sorted()` on 20,000 random pairs (length 0–8, duplicates, empty lists).
