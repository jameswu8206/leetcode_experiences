---
type: experience
status: historical
updated: 2026-12-07
problem: 198
difficulty: Medium
pattern: 1D DP over prefixes; take-or-skip
result: solved-with-help
aliases: [LeetCode 198, house robber, rob, take or skip DP, best over prefix, optimal substructure]
---
# LC 198: House Robber

You cannot decide house *i* by looking **forward**. Instead, **summarize backward**:
`best[i]` = the best total from houses `0..i`. House *i* has only two options
(skip it, or rob it and therefore skip *i−1*), so
`best[i] = max(best[i-1], best[i-2] + nums[i])`. Each `best` value already stands
for **all** plans in its prefix, which is why looking back two answers covers
every case.

## Problem and pattern

Non-negative amounts in a row of houses; no two adjacent houses may be robbed.
Return the maximum total.

**Pattern:** 1D DP over prefixes with a take-or-skip choice. It applies because
the constraint is **local**: house *i* only conflicts with *i−1*, so the only fact
the future needs about the past is "was the last house robbed?".

## My approach

~~~python
def rob(nums):
    best = [0] * len(nums)
    best[0] = nums[0]
    if len(nums) == 1:
        return nums[0]
    best[1] = max(nums[0], nums[1])
    for i in range(2, len(nums)):
        best[i] = max(best[i-1],               # skip i
                      best[i-2] + nums[i])     # rob i, so i-1 is guaranteed skipped
    return best[-1]
~~~

(Mine wrote the `max` as an `if/else`; same logic.) Time O(n), space O(n);
O(1) with two variables, see Next step.

Hand check on `[2, 1, 1, 2]`, the input that broke my first idea:

| i | nums[i] | skip: best[i-1] | rob: best[i-2] + nums[i] | best[i] |
| --- | --- | --- | --- | --- |
| 0 | 2 | — | 2 | 2 |
| 1 | 1 | 2 | 1 | 2 |
| 2 | 1 | 2 | 2 + 1 = 3 | 3 |
| 3 | 2 | 3 | **2 + 2 = 4** | **4** |

At i = 3 the rob case reaches back to `best[1]` = {house 0}: the plan {0, 3}
skips **two** houses in a row, and the plan {0, 2} that was best at i = 2 is
dropped. `best[i]` is "best if the street ended here", not a committed decision.

## Mistakes, in order

| # | What I did | Why it is wrong | Fix |
| --- | --- | --- | --- |
| 1 | Sum of odd indices vs sum of even indices | Assumes the best plan alternates perfectly. `[2,1,1,2]`: both sums are 3, the answer is 4 (houses 0 and 3, skipping two). | Prefix DP: take-or-skip at each house |
| 2 | Rob case used `best[i-1] + nums[i]` | `best[i-1]` may include house *i−1*, so this can rob neighbours. With `nums ≥ 0` the skip branch could never win. | Rob case reaches back to `best[i-2]` |
| 3 | Preallocated `best = [0]*n` **and** used `append` | `append` adds after the n zeros, so `best[i-1]` read the untouched zeros. `[2,1,1,2]` returned 2, array `[2,0,0,0,3,1,2]`. | Preallocate and assign `best[i] = ...` (or start small and append), not both |

Avoided: with `best[i-2]`, the step `i = 1` would read `best[-1]` = the last
element (Python negative index, the trap from LC 160), so `best[1]` is set
explicitly and the loop starts at 2.

## Mental model

My doubt was: "if the best plan needs houses on both sides of a split, doesn't
cutting into sections lose it?" The answers:

- **It splits at the one place houses interact.** Every plan for `0..i` either
  skips *i* (then it is a plan for `0..i-1`, at most `best[i-1]`) or robs *i*
  (then it must skip *i−1*, the rest is a plan for `0..i-2`, at most `best[i-2]`).
  House *i−2* may be robbed inside `best[i-2]`; it is not adjacent to *i*.
- **Why only one plan per prefix is kept (swap argument).** House *i* cannot see
  *which* houses an earlier plan robbed, only whether *i−1* was robbed. Two plans
  that look the same to the future are interchangeable, so the weaker one can
  never win later. Brute force keeps every valid plan (a number that grows
  exponentially); DP keeps one per "what the future can see".
- **General DP test:** *what does the future need to know about the past?* Small
  answer → DP. If house *i* conflicted with arbitrary earlier houses, a couple of
  numbers could not summarize the past and this DP would fail. Here it is
  **optimal substructure**.
- **Two ways to define the state.** `best[i]` = best over `0..i`, robbed or not
  (answer is `best[-1]`). Or "ends here" style with two states, as in
  [LC 221](LC%200221%20-%20Maximal%20Square.md): `rob[i] = skip[i-1] + nums[i]`,
  `skip[i] = max(rob[i-1], skip[i-1])`, answer `max(rob[-1], skip[-1])`. The
  two-state form names the state ("was the last house robbed?") and carries to
  LC 213 and 337.

## Next step

- O(1) space: `best[i]` reads only the last two values. Hint: two variables
  starting at 0 (an empty prefix is worth 0); this also removes the `len == 1`
  and `i = 1` special cases, the "base case is the empty thing" idea from
  [LC 226](LC%200226%20-%20Invert%20Binary%20Tree.md).
- Recover the actual houses: walk backward from the end, checking which case won.
- Related: LC 213 (houses in a circle), 337 (houses on a tree), 740 (delete and
  earn), 70 / 746 (climbing stairs, same recurrence shape).

## Evidence

Claude project chat "leetcoding", 2026-12-07. Attempts and the final code are
from the chat. Re-run in Python 3: the parity version returns 3 on `[2,1,1,2]`;
attempt 3 returns 2 with array `[2,0,0,0,3,1,2]`; the final code matched brute
force over all non-adjacent subsets on 20 000 random arrays (length 1–14, values
0–400), 0 mismatches. LeetCode submission result was not seen.
