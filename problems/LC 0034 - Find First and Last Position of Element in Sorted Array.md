---
type: experience
status: historical
updated: 2026-12-18
problem: 34
difficulty: Medium
pattern: Binary search for a boundary (first T of a monotone predicate)
result: solved-with-help
aliases: [LeetCode 34, search range, searchRange, first and last position, lower bound, upper bound, bisect_left, bisect_right, binary search boundary]
---
# LC 34: Find First and Last Position of Element in Sorted Array

Don't binary-search for the target. Search for a **fence**: the first index
where a yes/no question flips from F to T. `>= target` puts the fence at the
first target. `> target` puts it just after the last target, so the right end
is that fence − 1.

## Problem and pattern

Given a sorted array, return `[first, last]` index of `target`, or `[-1, -1]`, in O(log n).

**Pattern:** binary search over a monotone predicate. Sorted data makes
`nums[i] >= x` look like `F…F T…T`, so there is exactly one fence.

## My approach

~~~python
def searchRange(self, nums, target):
    def first_T(nums, target, strict):
        lo, hi = 0, len(nums)          # hi = len: slot for "no T at all"
        while lo < hi:
            mid = (lo + hi) // 2
            ok = nums[mid] > target if strict else nums[mid] >= target
            if ok:
                hi = mid               # mid may be the fence: keep it
            else:
                lo = mid + 1           # mid is F: drop it
        return lo
    L = first_T(nums, target, False)   # first index with value >= target
    R = first_T(nums, target, True) - 1  # first > target, minus 1
    if L == len(nums) or nums[L] != target:
        return [-1, -1]
    return [L, R]
~~~

Guarantee kept in the loop: everything left of `lo` is F, everything from `hi`
on is T. When `lo == hi`, that position is the fence. Two searches:
O(log n) time, O(1) space.

## Mistakes, in order

| # | What I did | Why it is wrong | Fix |
| --- | --- | --- | --- |
| 1 | Find one target, then scan outward | O(n) on `[8,8,…,8]` | Two boundary searches |
| 2 | `mid = mid + len//2` / `mid = mid//2`, no `lo`/`hi` | Jumps out of range or back over the part already ruled out; loops forever if the target is missing | Keep an interval `[lo, hi)` and halve it |
| 3 | `nums[left] == target and left >= 0` | Reads `nums[-1]` before the bounds check (same mistake as 160, 438, 647) | Bounds check first |
| 4 | Question `nums[mid] < target` | Gives `T…T F…F`: the wrong shape, so the search runs off the right end and returns `len` → `[-1,-1]` | `>=` (non-strict), `>` (strict) |
| 5 | `lo = mid` | With `hi = lo + 1`, `mid = lo` repeats forever | F means `mid` is not the answer: `lo = mid + 1` |
| 6 | Not-found check `L < 0 or R >= len` | Neither can happen; a missing target returns its **insertion point** | `L == len(nums) or nums[L] != target`, with the length test first |

## Mental model

~~~
nums:        5  7  7  8  8  10   | end
>= 8 ?       F  F  F  T  T  T    | T*   fence 3 → L = 3
>  8 ?       F  F  F  F  F  T    | T*   fence 5 → R = 4
~~~

`T*` is the imaginary slot at `len`: "no T anywhere" needs its own answer,
the same n+1 positions idea as `ok[0]` in 139. Each step checks `mid` and
moves one marker. T keeps `mid` (`hi = mid`), F throws it away (`lo = mid + 1`).

## Reshape and transfer

- **Model to avoid:** "binary search = look for the value, then patch the edges".
- **Reshape:** "first X" or "last X" in sorted data → choose a yes/no question
  shaped `F…F T…T` → find its first T. Last X = first T of the next question − 1.
- **Transfers to:** 35 (search 1 as it is), 278 (question = `isBadVersion`),
  704, 875 / 1011 (binary search on the **answer**: "is speed k enough?").
  In Python: `bisect_left` = search 1, `bisect_right` = search 2.

## Next step

Re-solve from a blank editor without looking: **in 1 day, in 3 days, and in
1 week**. Write the guarantee as a comment first, then the two branches. Then
LC 35 and 278 (same function), then 875.

## Evidence

Claude project chat "leetcoding", 2026-12-18. The review gave the `first_T`
skeleton with blanks and an interactive stepper; James fixed `<`, `lo = mid`
and the not-found check, and reported that it passed. Python 3: it matched a
linear scan, and `bisect_left` for the left end, on 50,000 random sorted arrays
(length 0–12, with duplicates, targets inside and outside the range).
