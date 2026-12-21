---
type: experience
status: historical
updated: 2026-12-21
problem: 31
difficulty: Medium
pattern: Next permutation (rightmost pivot, smallest increase, minimal suffix)
result: solved-with-help
aliases: [LeetCode 31, next permutation, next greater arrangement, lexicographic order, pivot and suffix]
---
# LC 31: Next Permutation

Minimize the **increase**, not the number of swaps: change the rightmost
position that can grow, grow it by the least, then make everything after it minimal.

## Problem and pattern

Rearrange `nums` in place into the next permutation in lexicographic order; if it
is already the largest, wrap around to the smallest. O(1) extra memory is required.

**Pattern:** odometer. A **descending suffix is maxed out**: no rearrangement
of it is larger. So the digit just left of the longest descending suffix (the
pivot) must change.

## My approach

1. **Where:** scan from the right while `nums[i] >= nums[i+1]`. The stop is the
   pivot; `i == -1` means the whole array is maxed out.
2. **What:** scan from the right for the first value `> nums[i]`. The suffix is
   descending, so the first one met is the smallest larger one. Swap.
3. **Minimize the rest:** put `nums[i+1:]` in ascending order. With `i == -1` this is
   the whole array, so the wrap-around needs no special case.

O(n log n) time and O(n) extra space because of `sorted` on a slice.

~~~python
def nextPermutation(self, nums):
    i = len(nums) - 2
    while i >= 0 and nums[i] >= nums[i + 1]:
        i -= 1
    if i >= 0:
        j = len(nums) - 1
        while nums[i] >= nums[j]:       # >= : skip equal values too
            j -= 1
        tmp = nums[j]
        nums[j] = nums[i]
        nums[i] = tmp
    nums[i+1:] = sorted(nums[i+1:])     # slice assignment writes into nums
~~~

## Mistakes, in order

| # | What I did | Why it is wrong | Fix |
| --- | --- | --- | --- |
| 1 | Aimed for the fewest swaps | The target is the smallest larger permutation; swaps are not what is minimized | Minimize the increase |
| 2 | `nxt = nums`, then `if nxt == nums` | Alias, not a copy: always `True` | Track the case through `i == -1` |
| 3 | `nums = sorted(nums)` | Rebinds the local name; the caller's list is unchanged | `nums.sort()` or `nums[:] = ...` |
| 4 | Compared every element with the **last** one (twice) | `[2,3,1]`: nothing is `< 1`, so no pivot; `[1,3,5,4,2]`: picks 1 instead of 3 | Compare neighbours to find the pivot |
| 5 | One loop for both pivot and replacement | "Where" and "what" are different questions | Two scans |
| 6 | Left the suffix as it was after the swap | `[1,3,2]` → `[2,3,1]`, expected `[2,1,3]` | Put the suffix in ascending order |
| 7 | `nums[k:].sort()` | Sorts a temporary copy | `nums[k:] = sorted(nums[k:])` |
| 8 | `while nums[i] > nums[j]` | Stops on an equal value: `[1,5,1]` → `[1,1,5]`, smaller than the input | `>=` |

## Mental model

~~~
1  3 | 5  4  2     suffix descending = maxed out, pivot = 3
   ^      ^        from the right, first value > 3 is 4
1  4 | 5  3  2     swapped; suffix is still descending
1  4 | 2  3  5     ascending = smallest
~~~

One invariant, "the suffix is descending", gives all three steps: the pivot test
is one neighbour comparison, the first larger value from the right is the smallest larger one,
and ascending order is just a reversal.

## Reshape and transfer

- **Model to avoid:** "find a swap that makes it bigger", with one loop measured
  against the last element.
- **Reshape:** rightmost position that can grow → smallest growth → smallest rest.
- **Transfers to:** 556 (same algorithm on digits, plus the 32-bit limit), 1053
  (mirror image: largest smaller permutation with one swap; duplicates are the trap),
  46 / 47 (generate permutations in order by repeating this step).

## Next step

- Meet the O(1) memory requirement: the suffix is descending, so reverse it with two
  converging pointers instead of `sorted`. Time becomes O(n).
- Then 556 without looking, and 1053.

## Evidence

Claude project chat "leetcoding", 2026-12-21. Hints, the pivot scan and the `>=`
fix came from Claude; James wrote the replacement scan, swap and suffix step, and
reported the final version correct. Python 3: matched a brute force over all
distinct permutations on 20,000 random arrays (length 1–6, values 0–4, so with
duplicates); the reversal version matched too. Confirmed `>` fails on `[1,5,1]`.
