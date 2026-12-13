---
type: experience
status: historical
updated: 2026-12-13
problem: 128
difficulty: Medium
pattern: Hash set membership; count each run once (canonical start or consume-on-visit)
result: solved-with-help
aliases: [LeetCode 128, longest consecutive sequence, longestConsecutive, hash set, sequence start, x-1 not in set, consume visited, amortized O(n)]
---
# LC 128: Longest Consecutive Sequence

Sorting only gives "is `x+1` next to `x`?". A **hash set** answers that
membership question in O(1). To stay O(n), each run must be walked **once**:
either start only at its canonical start (`x-1 not in s`) or delete numbers as
they are visited.

## Problem and pattern

Length of the longest run of consecutive integers in an unsorted array, in O(n).

**Pattern: hash set + count each group once.** The numbers form 1-D chains
`x — x+1`; the task is the longest chain.

## My approach

Expand up and down from each number, **removing** every visited number from the
set (flood fill with a visited set on a 1-D graph):

~~~python
def longestConsecutive(self, nums):
    s = set(nums)
    longest = 0
    for i in nums:                 # iterate nums: s shrinks during the loop
        count = 0
        up = down = i
        while True:
            if up in s:
                s.remove(up); count += 1; up += 1
            elif down - 1 in s:
                s.remove(down - 1); count += 1; down -= 1
            else:
                break
        longest = max(longest, count)
    return longest
~~~

Each number is removed at most once, so total work is O(n) amortized; a later
`i` from a used chain does one failed check. O(n) space. Passed, felt slow:
constant factors (writes + up to 2 lookups per step, duplicates re-checked) and
LeetCode runtime noise, not complexity.

## Mistakes, in order

| # | What I did | Why it is wrong | Fix |
| --- | --- | --- | --- |
| 1 | `if i not in s: s.add(i)` loop to build the set | Redundant: `add` already ignores duplicates | `s = set(nums)` |
| 2 | Read "a bit slow" as a complexity problem | It was already O(n) amortized; percentile is noisy | Count total work across all iterations before optimizing |

Not a mistake, but a trap avoided: `for i in s:` while removing from `s` raises
`RuntimeError: Set changed size during iteration`. Iterating `nums` was the
correct choice for the consume version.

## Mental model

~~~
s = {1, 2, 3, 4, 100, 200}
     ^ start (0 not in s): walk 1→2→3→4   length 4
     2, 3, 4: x-1 in s → not a start, skip
     100, 200: starts, length 1
~~~

Two ways to never walk a chain twice:

| | Consume (mine) | Canonical start |
| --- | --- | --- |
| Idea | Delete each number when walked | Walk only from `x` with `x-1 not in s` |
| Mutates set | Yes | No |
| Loop over | `nums` | the set (duplicates skipped) |
| Transfers to | Flood fill / Number of Islands (erase visited) | "count each group once from its canonical rep" |

## Reshape and transfer

- **Wrong model:** "O(n) forbids sorting, so I need a clever ordering."
- **Reshape:** order is not needed, only **membership** → hash set; correctness
  of O(n) comes from **amortization** (each element touched O(1) times in total),
  not from each loop being short.
- **Same idea as** LC 200 (count on first touch, erase the component) and LC 124
  (count each path at its unique top node).
- **Transfers to:** LC 298 / 549 (consecutive in a tree), 1 (two-sum: set or dict
  membership), Union-Find version of 128.

## Next step

Write the canonical-start version (`for x in s: if x-1 not in s: walk up`) and
compare. Then the Union-Find version (union `x` with `x+1` when both exist,
answer = largest component size).

## Evidence

Claude project chat "leetcoding", 2026-12-12. Hint-first (set membership, naive
walk is O(n²) on `[1..n]`, start check). James's consume version passed on
LeetCode. Linux, Python 3: matched a reference on 20,000 random arrays (length
0–12, values −6..6, duplicates). The canonical-start version was shown but not
written by James.
