---
type: experience
status: historical
updated: 2026-12-14
problem: 448
difficulty: Easy
pattern: Hash set membership; index-as-hash (values in [1, n] name slots)
result: solved
aliases: [LeetCode 448, find all numbers disappeared in an array, findDisappearedNumbers, missing numbers, index as hash, sign marking, in-place marking]
---
# LC 448: Find All Numbers Disappeared in an Array

Read the value range first. Values in `[1, n]` with `n` slots means the
loop bound is just `n`. It also means every value names a slot in the array,
so the array can be its own "seen" table, which is the O(1)-space follow-up.

## Problem and pattern

`nums` has length `n` and values in `[1, n]`, some repeated. Return every value
in `[1, n]` that does not appear. Follow-up: no extra space (the output doesn't
count), O(n) time.

**Pattern:** hash set membership, then **index-as-hash**: when the values fit the
index range, value `v` maps to slot `v - 1`.

## My approach

First attempt (one shot, passed): find the largest value, raise it to at least
`len(nums)`, put `nums` in a set, and collect `1..largest` values that are not in
the set. O(n) time, O(n) extra space.

Simplified:

~~~python
s = set(nums)
return [i for i in range(1, len(nums) + 1) if i not in s]
~~~

## Mistakes, in order

| # | What I did | Why it is wrong | Fix |
| --- | --- | --- | --- |
| 1 | Computed `largest` and raised it to `len(nums)` | Not wrong, but unnecessary: the constraint `1 ≤ nums[i] ≤ n` already fixes the bound at `n` | Read the constraints first; loop `range(1, n + 1)` |
| 2 | Used a set | Fine for the main question, but it misses the follow-up (O(1) extra space) and ignores what the value range allows | Mark inside `nums` itself (next step) |

## Mental model

~~~
index:  0  1  2  3  4  5  6  7
nums:   4  3  2  7  8  2  3  1        value v → slot v-1
seen:   ✓  ✓  ✓  ✓  .  .  ✓  ✓        slots 4, 5 never hit → 5, 6 missing
~~~

Same picture as a set, but the "seen" row can be stored in the array itself if
the mark can be undone (the original value must still be readable).

## Reshape and transfer

- **Wrong / overcomplicated model:** derive the range from the data, and keep
  "seen" in a separate container.
- **Reshape:** the constraint gives both the range and a perfect hash (`v → v-1`)
  for free. Encode "seen" in a spare part of each slot. Same idea as 136/461
  (XOR, bits): a smarter encoding replaces a container.
- **Transfers to:** LC 442 (find all duplicates), 41 (first missing positive),
  287 (find the duplicate: also the Floyd version from 142), 268 (missing number:
  sum or XOR).

## Next step

Write the O(1)-space version. Hint: for each value, mark slot `|v| - 1` in a way
that is reversible (what can you change about an int and still read its
magnitude?); the slots left unmarked give the answer. Then do LC 442 with the
same marking.

## Evidence

Claude project chat "leetcoding", 2026-12-14. James's set version passed on
LeetCode on the first submission. Linux, Python 3: his version and an in-place
sign-marking reference matched `sorted(set(range(1, n+1)) - set(nums))` on
20,000 random arrays (n ≤ 30). The in-place version was not written by James
yet.
