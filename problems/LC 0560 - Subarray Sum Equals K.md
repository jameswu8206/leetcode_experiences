---
type: experience
status: historical
updated: 2026-12-23
problem: 560
difficulty: Medium
pattern: prefix sum + dict of counts
result: solved-with-help
aliases: [LeetCode 560, subarray sum equals k, subarraySum, prefix sum, running sum, Two Sum on running sums, front and remaining]
---
# LC 560: Subarray Sum Equals K

Stand at every position and ask: **how many fronts can I cut off so that exactly
`k` remains?** Look up what you need (`cur - k`), store what you are (`cur`).

## Problem and pattern

Count the contiguous subarrays whose sum is `k`. Values can be negative.

**Pattern: prefix sum + dict of counts.** A subarray has no gaps, so two cuts
describe it completely, and its sum is one running sum minus an earlier one.

| Word in the statement | Gaps allowed? | Usual tool |
| --- | --- | --- |
| subarray / substring | no | running sum, sliding window |
| subsequence | yes, order kept | DP |
| subset / combination | yes, order ignored | backtracking, DP |

## My approach

~~~python
seen = {0: 1}                 # the empty front: cut nothing, keep everything
cur = 0
count = 0
for x in nums:
    cur += x                  # extend the total
    if cur - k in seen:       # how many fronts leave exactly k?
        count += seen[cur - k]
    if cur not in seen:       # today's total can be a front later
        seen[cur] = 1
    else:
        seen[cur] += 1
return count
~~~

O(n) time and space. **No block is counted twice:** each one is counted only at its
last index, and two matches there mean two different starts.

## Mistakes, in order

| # | What I did | Why it is wrong | Fix |
| --- | --- | --- | --- |
| 1 | Recursion that picks `nums[i]`, then continues on the rest | Skips elements, so it builds subsets (LC 39 thinking), not subarrays | Contiguous → two cuts → running sums |
| 2 | Recursed on `nums[i:]` with `i = 0` | Same list again: infinite recursion | Dropped with the reshape |
| 3 | `self.count = 0` inside the recursive function, `target` undefined, nothing returned | The count resets on every call; `NameError`; `None` | One loop, one local counter |
| 4 | Logged `cur - k` instead of `cur` | Logs the total I was *searching for*, not the one I *had*. `[1,1,1]`, 2 → 1, correct 2 | Look up `cur - k`, store `cur` |

Confusions on the way: I worried that repeated **numbers** break the count. Positions
are counted, not values; what matters is repeated **running sums**, which is why
the dict stores counts. I also called the subtracted part the "block"; it is the
**front**, and the block is what remains.

## Mental model

~~~
|---- front ----|-- remaining --|
|------------- cur -------------|

remaining = cur - front = k   →   front = cur - k
~~~

Odometer picture: a running sum is an odometer reading, and the distance between two
towns is the later reading minus the earlier one. "Which town is exactly `k` km
back?" = "where did the odometer read `cur - k`?"

Trace, `nums = [3, 2, -2, 5]`, `k = 5`:

~~~
cut:      0        3        5        3        8
          |   3    |   2    |  -2    |   5    |
~~~

| `x` | `cur` | front needed | `seen` before | add | remaining pieces |
| --- | --- | --- | --- | --- | --- |
| 3 | 3 | -2 | `{0:1}` | 0 | none |
| 2 | 5 | 0 | `{0:1, 3:1}` | 1 | `[3,2]` (needs the empty front) |
| -2 | 3 | -2 | `{0:1, 3:1, 5:1}` | 0 | none |
| 5 | 8 | 3 | `{0:1, 3:2, 5:1}` | **2** | `[2,-2,5]` and `[5]` |

Total 3. Order matters: look up **before** logging, or with `k = 0` the current
total matches itself and an empty block is counted (`[1]`, 0 → 1, correct 0).

## Reshape and transfer

- **Wrong model:** build sums by choosing elements, one recursion per choice.
- **Reshape:** fix the right end; state = `cur` + `{running sum: times seen}`; one
  lookup replaces every possible start.
- **Same idea as:** [LC 437](LC%200437%20-%20Path%20Sum%20III.md), which is this lookup on
  a tree path plus an undo. An array has no branches, so there is no undo.
- **Cue:** contiguous + exact sum + negatives possible. Negatives rule out the usual
  shrinking window, because growing the window no longer always grows the sum.
- **Transfers to:** LC 1 (look up `target - x`, store `x`), 974 (store `cur % k`), 525
  (0 → -1, store the first index), 930, 1248.

## Next step

1. By hand: `[2, 2, -2, 2]`, `k = 2`. Write `cur`, the front needed and the times seen
   at each position before checking.
2. Rewrite from a blank page and explain `{0: 1}` in one sentence.
3. LC 974: when do two running sums differ by a multiple of `k`?

## Evidence

Claude project chat "leetcoding", 2026-12-23. James pasted the recursive draft, the
version with mistake 4, and the final version; its LeetCode result was not stated.
The skeleton and the reshape came from hints. Checked on Linux with Python 3: the
final version matched an all-subarrays brute force on 20,000 random arrays
(length 1–12, negatives included), and mistake 4 and the `k = 0` order bug were
reproduced.

The hand exercise and the blank-page rewrite have not been done yet.
