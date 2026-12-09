---
type: experience
status: historical
updated: 2026-12-09
problem: 148
difficulty: Medium
pattern: merge sort; representation boundary (nodes → list → nodes)
result: solved-with-help
aliases: [LeetCode 148, sort list, sortList, linked list merge sort, slow fast pointers, dummy node, list vs node thinking]
---
# LC 148: Sort List

Choose **one representation** per function and keep the whole call chain on it.
Converting at the edges (nodes → values, sort, values → nodes) is a valid design,
but it skips the linked-list skills the problem is testing. In node form, a
position is a **reference you hold and move** (a `ListNode*`), not an index you
compute.

## Problem and pattern

Sort a singly linked list (up to 5×10⁴ nodes) in O(n log n). Follow-up: O(1)
extra space.

**Pattern: merge sort.** Split in half, sort each half, merge. On a linked
list, "split" means slow/fast pointers plus a cut, and "merge" means relinking
nodes.

## My approach

Accepted version: convert at the boundary. Copy the values into a Python list,
merge-sort it with my own `merge` / `mergeSort`, then write the values back
through a separate cursor. O(n log n) time, O(n) extra space.

~~~python
def merge(left, right):
    merged = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] > right[j]:
            merged.append(right[j]); j += 1
        else:
            merged.append(left[i]); i += 1
    merged.extend(right[j:])          # at most one of these is non-empty
    merged.extend(left[i:])
    return merged

def mergeSort(nums):
    if len(nums) <= 1:
        return nums
    mid = len(nums) // 2
    return merge(mergeSort(nums[:mid]), mergeSort(nums[mid:]))

# in sortList:
node = head; vals = []
while node is not None:
    vals.append(node.val); node = node.next
vals = mergeSort(vals)
node = head                           # separate cursor; head stays the handle
for v in vals:
    node.val = v; node = node.next
return head
~~~

## Mistakes, in order

| # | What I did | Why it is wrong | Fix |
| --- | --- | --- | --- |
| 1 | `mergeSort` used `len` / slicing while `merge` used `.val` / `.next`, both on the same input | Mixed representations: a node has no length and cannot be sliced, and a Python list has no `.next` | Fix each helper's input/output type and keep the chain on one type |
| 2 | No base case, `merge` result discarded, `return ls` undefined, `sortList` returned nothing | Infinite recursion / `NameError` / `None` | `if len(nums) <= 1: return nums`; `return merge(...)` |
| 3 | Leftover chosen by `if len(right) > len(left)` | Compares **total** lengths, not what remains: `merge([1,2,3],[4,5])` → `[1,2,3]` | Extend both tails (one is empty); in node form, `tail.next = left or right` |
| 4 | Write-back advanced `head`, then returned `head` | `head` is `None` after the loop (same as moving `self.root` in 208) | Separate cursor; never move the handle you return |

## Mental model

| List thinking | Node thinking (C: `ListNode*`) |
| --- | --- |
| `i = 0`, `i += 1` | `cur = head`, `cur = cur.next` |
| `while i < len(a)` | `while cur is not None` |
| `merged = []`, `append(x)` | `dummy = ListNode(); tail = dummy`; `tail.next = node; tail = tail.next` |
| `extend(a[i:])` | `tail.next = cur` (one link brings the rest) |
| `a[:mid]`, `a[mid:]` | slow/fast to the middle, then `slow.next = None` |
| `len(a)` | not available: walk and count, or design so you do not need it |

My list `merge` loop is already the node merge with `i`/`j` replaced by
references. Background: [pointers and `p->next`](https://github.com/jameswu8206/Brain-wiki-james/blob/main/Concepts/Scientific%20Computing%20and%20Software/C%20Pointers%2C%20Arrays%2C%20Strings%2C%20and%20Lifetime.md#arrays-and-pointers).

## Reshape and transfer

- **Wrong model:** "sorting = operations on an indexable container", so I reached
  for `len`/slicing on nodes and then patched the mismatch.
- **Reshape:** treat a node variable as a pointer. Split by **moving pointers**
  (slow/fast) and **cutting a link**. Merge by **relinking** behind a dummy
  head, so the empty-result case and the leftover each become one assignment,
  not a special case.
- **Transfers to:** LC 21 (merge step alone), 876 (slow/fast middle), 234
  (middle + reverse), 143 (middle + reverse + merge), 23 (k-way merge), 19
  (dummy head).

## Next step

LC 21 by translating my own `merge` row by row with the table, then LC 876, then
redo 148 in node form. Hint for the split: start `fast = head.next`, so that
for 2 nodes `slow` stops on the first one and the cut actually shrinks the list.
O(1)-space follow-up: bottom-up merge (runs of 1, 2, 4, … with no recursion).

## Evidence

Claude project chat "leetcoding", 2026-12-09. James pasted the mixed-representation
draft, the version with mistakes 3–4, and the accepted version ("worked").
Checked on Linux with Python 3: mistake 3 was reproduced (`merge([1,2,3],[4,5])` →
`[1,2,3]`, `[4,2,1,3]` → `[1,2,4]`). The final version matched `sorted()` on 5,000
random lists (length 0–12, duplicates) and ran in 0.096 s at n = 5×10⁴.

The node-form version has not been written yet.
