---
type: experience
status: historical
updated: 2026-12-19
problem: 33
difficulty: Medium
pattern: Binary search for a boundary (first T of a monotone predicate)
result: solved-with-help
aliases: [LeetCode 33, rotated sorted array, search rotated, rotation pivot, find minimum rotated, two-pass binary search]
---
# LC 33: Search in Rotated Sorted Array

A rotated array isn't sorted, but it has a fence. The question `nums[i] <= nums[-1]`
is shaped `F…F T…T`, and its first T is the rotation point `k`. After that, it's
an ordinary search on one sorted run. Two boundary searches chained together, no new template.

## Problem and pattern

Find the index of `target` in a sorted array rotated at an unknown pivot
(distinct values), or -1, in O(log n).

**Pattern:** binary search over a monotone predicate. What decides it is not
"sorted" but "can I decide a side at `mid`?". Comparing with the fixed pivot
`nums[-1]` splits the array into two value bands:
the left run (all `> nums[-1]`) and the right run (all `<= nums[-1]`).

## My approach

1. `k = first T of nums[i] <= nums[-1]`, the index of the minimum.
2. Choose the run with **the same comparison**: `target <= nums[-1]` → `[k, n)`,
   otherwise `[0, k)`.
3. Lower-bound search on that run (first T of `nums[i] >= target`), then
   check equality.

O(log n) time, O(1) space.

~~~python
def search(self, nums, target):
    def first_t(nums):
        lo, hi = 0, len(nums)
        while lo < hi:
            mid = (lo + hi) // 2
            if nums[mid] <= nums[-1]:   # <= : nums[-1] itself is always T
                hi = mid
            else:
                lo = mid + 1
        return lo                       # k = index of the min
    def binary(nums, k, n):             # bounds, not a slice: no copy, no offset
        lo, hi = k, n
        while lo < hi:
            mid = (lo + hi) // 2
            if nums[mid] < target:
                lo = mid + 1
            else:
                hi = mid
        if lo >= len(nums):             # insertion point can be one past the end
            return -1
        if nums[lo] != target:
            return -1
        return lo
    k = first_t(nums)
    if target <= nums[-1]:              # same comparison as the predicate
        return binary(nums, k, len(nums))
    return binary(nums, 0, k)
~~~

(The accepted version checks `lo >= len(nums)` instead of the run's own `hi`.
That works only because `nums[k]`, the min, can never equal a target `> nums[-1]`:
correct by accident.)

## Mistakes, in order

| # | What I did | Why it is wrong | Fix |
| --- | --- | --- | --- |
| 1 | Worried that `mid = (lo+hi)//2` "points the wrong way" after rotation | `mid` is fine; what breaks is the **decision** "`target < nums[mid]` → left", which assumes the whole range is sorted | Find a predicate that can decide a side at `mid` |
| 2 | `mid` computed once, before the loop | Same index tested every time | Recompute `mid` inside the loop |
| 3 | `for i in range(len(nums))` as the loop | O(n) steps; the loop should stop when the interval is empty | `while lo < hi` |
| 4 | Stored the predicate in an `ok[]` array (and never defined it) | Evaluating all n positions defeats log n; the predicate is computed only at `mid` | Compute it on the fly |
| 5 | `nums[mid] < nums[-1]` | `nums[-1] < nums[-1]` is F, so when the min is last (`[2,3,4,5,1]`, or `[1]`) everything is F → `k = n`, empty run, -1 | `<=`: the last slot is always T, so a T exists |
| 6 | Slices `nums[:len-k]` / `nums[len-k:]` | Confused `k` (index of min) with the shift amount of the negative-index trick | Runs are `[0, k)` and `[k, n)` |
| 7 | Run choice `target < nums[-1]` → left part | Flipped: the right run holds the values `<= nums[-1]` | Decide with the predicate's own comparison |
| 8 | Searched a slice | A slice copies (O(n)) and starts a new index system (returned index off by `k`) | Pass `lo, hi` bounds on the original list |
| 9 | `nums[lo]` after the search | Lower bound returns the **insertion point**, which can be `hi` → `IndexError` | Bounds check before reading |

## Mental model

~~~
nums      = [4, 5, 6, 7, 0, 1, 2]
P(i): nums[i] <= nums[-1]
             F  F  F  F  T  T  T
                         ↑ k = 4 (min)
left run  [0, k): values >  nums[-1]
right run [k, n): values <= nums[-1]
~~~

Binary search needs a test at `mid` that safely throws away half, not a sorted
array. Before writing code, put the fixed element itself into the predicate:
`nums[-1] <= nums[-1]` is T, so a T is guaranteed and `k` is always a real index.

## Reshape and transfer

- **Model to avoid:** "binary search needs a sorted array, so rotation needs a
  special branchy search".
- **Reshape:** find a fence with the predicate (`<= nums[-1]`) → the problem
  becomes a normal sorted search. Equivalent: a virtual sorted index `i` maps to
  real index `(i + k) % n` = `nums[i + k - n]` in Python, then one plain search over `[0, n)`.
- **Transfers to:** 153 (just `first_t`), 35 / 704 / 34 (just `binary`),
  162 (predicate `nums[i] > nums[i+1]`), 875 / 1011 (binary search on the answer).
- **Where it breaks:** duplicates (81, 154). With `[1,1,1,0,1]` everything is T, so `k = 0`
  is wrong. When `nums[mid] == nums[-1]`, no side can be decided → `hi -= 1`, worst case O(n).

## Next step

- Rewrite with the run's own bound in the final check (`lo < hi_of_run`).
- One-pass version as a hint: at `mid`, one half is always sorted
  (`nums[lo] <= nums[mid]` → left half sorted). Check the target's range on the
  sorted half and go to the other half otherwise.
- Negative-index version: second loop over `[0, n)` reading `nums[i + k - n]`.
- Then 153 without looking, 81 / 154 for the duplicate case.

## Evidence

Claude project chat "leetcoding", 2026-12-19. Hints only (invariant, `T/F`
fence, index mapping); James wrote both searches, fixed `<=`, the run bounds and
the bounds check, and reported that it was accepted. Python 3: the accepted code
matched `list.index` on 50,000 random rotated arrays (length 1–12, distinct
values, targets inside and outside). Confirmed that the `<` variant returns
`k = 5` on `[2,3,4,5,1]`.
