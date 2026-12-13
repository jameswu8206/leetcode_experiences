---
type: experience
status: historical
updated: 2026-12-13
problem: 322
difficulty: Medium
pattern: 1D DP over amounts (unbounded knapsack, min); BFS shortest path over amounts
result: solved-with-help
aliases: [LeetCode 322, coin change, coinChange, fewest coins, greedy fails, last coin, dp[a-c]+1, BFS levels, pull vs push, pseudo-polynomial]
---
# LC 322: Coin Change

Largest-coin-first (greedy) is wrong for arbitrary coins. Think about the
**last coin**: `fewest(a) = 1 + min over c of fewest(a - c)`. Compute it for
every amount 0..`amount` (DP), or treat amounts as stairs and coins as jumps and
BFS level by level: **the round in which a stair is first reached is its dp
value**.

## Problem and pattern

Fewest coins (unlimited supply) summing to `amount`, or −1. `amount ≤ 10⁴`,
`len(coins) ≤ 12`.

**Pattern:** 1D DP over amounts (unbounded knapsack, min version), or BFS on the
graph `x → x + c` (every edge costs 1 coin, so fewest coins = shortest path).

## My approach

Final accepted version, BFS with level snapshot:

~~~python
def coinChange(self, coins, amount):
    if amount == 0: return 0
    q = [0]
    seen = {0}
    step = 0
    while q:
        step += 1                       # one round = one more coin
        for _ in range(len(q)):         # snapshot: only this round's stairs
            x = q.pop(0)
            for c in coins:
                nxt = x + c
                if nxt == amount:
                    return step
                if nxt < amount and nxt not in seen:
                    seen.add(nxt)       # mark on enqueue: pushed at most once
                    q.append(nxt)
    return -1
~~~

Correct because all jumps cost 1 and rounds are processed in order, so the first
round reaching a stair is its minimum. It terminates because coins are positive
(strictly forward, anything ≥ amount dropped); `seen` makes it fast (≤ amount
pushes). O(amount·n) checks; `pop(0)` adds an O(len q) shift per pop.

Bottom-up table (pull, no recursion, no hashing):

~~~python
INF = amount + 1
dp = [0] + [INF] * amount
for c in coins:
    for a in range(c, amount + 1):      # start at c: no negative index
        if dp[a - c] + 1 < dp[a]:
            dp[a] = dp[a - c] + 1
return dp[amount] if dp[amount] <= amount else -1
~~~

## Mistakes, in order

| # | What I did | Why it is wrong | Fix |
| --- | --- | --- | --- |
| 1 | Greedy: use as many of the largest coin as possible, then loop over counts | `[1,3,4]`, 6: greedy `4+1+1` = 3, optimal `3+3` = 2; trying counts turns into backtracking | Decide the **last** coin, try all coins, reuse subanswers |
| 2 | Hand-written merge sort to sort coins | `append(right)` not `right[j]`, returned `merge` not `merged`, no stopping base case; and the DP needs no sorting | `sorted(...)` if ever needed; don't spend OA time on it |
| 3 | Understood the recurrence but not "then what?" | Computing `fewest(amount)` directly recomputes subproblems (TLE without cache) | Fill every amount 0..`amount` in dependency order, or `@cache` |
| 4 | Asked whether `a - c < 0` was handled | It was: `if c <= a` guard (in Python `dp[-1]` silently reads the last slot) | Guard, or base case `a < 0 → inf`, or `range(c, amount+1)` |
| 5 | BFS: `x = q.pop(q[0])` | `pop` takes an **index**; `q[0]` is a stair value. `[5]`, 20: `q.pop(5)` on a 1-element list → IndexError | `q.pop(0)` |
| 6 | BFS: `step += 1` per dequeued stair, no level loop | Counts pops, not coins: `[1,3,4]`, 6 → 3 (correct 2) | `for _ in range(len(q))` snapshot (or two lists `level` / `nxt_level`) |

Side notes: `@cache` recursion is O(amount·n) but slow (call + hash per state,
recursion depth up to 10⁴); the dict `seen` was also O(1), the real reason for a
set was that the stored step was never read.

## Mental model

~~~
stairs:  0   1   2   3   4   5   6        coins = jumps +1, +3, +4
round 1: 0 → 1, 3, 4
round 2: 1 → 2, 5 (4 seen)   3 → 6  ✓  return 2
dp:      0   1   2   1   1   2   2        = round first reached
~~~

Same graph, two directions:

| | Standing on stair `a` | Order | Stops |
| --- | --- | --- | --- |
| DP (pull) | look **back** at `a-c`, take the cheapest + 1 | 0, 1, 2, … | never early |
| BFS (push) | look **forward** to `a+c`, mark "one more coin" | by cost | at first hit |

`@cache` recursion `fewest(a) → fewest(a-c)` is pull, top-down.

## Reshape and transfer

- **Wrong model:** forward greedy, commit to the biggest coin.
- **Reshape:** "last step" recurrence over all amounts; or shortest path with
  unit edges → BFS. Greedy only works with an exchange argument (e.g. 1, 5, 10,
  25); one counterexample means DP.
- **Neutral sentinel:** `inf` (or `amount + 1`) for "impossible" so `inf + 1`
  stays impossible inside `min`, no extra branch.
- **No asymptotic shortcut:** change-making is weakly NP-hard; O(amount·n) is
  pseudo-polynomial (polynomial in the value, not its digits). Speedups are
  constant factors (table instead of recursion) or early exit (BFS).
- **Transfers to:** LC 279 (perfect squares = coins 1, 4, 9, …), 518 (count
  ways: loop order matters), 377, 139 (reachable cuts), 70 / 746 (stairs), BFS
  with unit edges: 752, 127, 200.

## Next step

LC 279 Perfect Squares with the same BFS (two-list levels, no `pop(0)`), then
LC 518 Coin Change II and work out why coins-outer vs amount-outer gives
different counts.

## Evidence

Claude project chat "leetcoding", 2026-12-12/13. Hint-first: greedy
counterexample, recurrence, hand-filled dp table for `[1,3,4]`, 6, memo
recursion, BFS trace with every variable. James's final BFS passed on LeetCode.
Linux, Python 3: it matched the dp reference on 20,000 random cases (1–4 coins
from 1..14, amount 0–60); greedy gave 3 on `[1,3,4]`, 6 (correct 2); the
no-level BFS gave 3 on the same input. Timing at `[1,2,5]`, 10⁴: BFS 2.7 ms, dp
table 2.3 ms (one run, noisy). The two-list BFS and 279 were not written yet.
