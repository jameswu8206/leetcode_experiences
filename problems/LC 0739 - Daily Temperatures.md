---
type: experience
status: historical
updated: 2026-12-04
problem: 739
difficulty: Medium
pattern: next greater element; reuse later answers (jump pointers / monotonic stack)
result: solved-with-help
aliases: [LeetCode 739, daily temperatures, dailyTemperatures, next greater element, next warmer day, answer jumping, monotonic stack]
---
# LC 739: Daily Temperatures

Reusing answers you already computed was the right instinct, but I reused the
**wrong** ones. Yesterday's answer can only tell you where to **stop** a scan.
The answers of the days **ahead** let you **skip whole blocks**. Only skipping
makes the algorithm O(n), and skipping requires filling the answers **right to
left**.

## Problem and pattern

For each day `i`, return how many days until a strictly warmer temperature, or 0
if none. `n` ≤ 10⁵, so O(n²) times out.

**Pattern: next greater element.** If day `j > i` is **not** warmer than day `i`,
then every day strictly between `j` and `j + ans[j]` is ≤ `T[j]` ≤ `T[i]`. None
of them can be the answer for `i`, so you can jump straight to `j + ans[j]`.

## My approach

Loop `i` from the second-to-last day down to 0, so every `ans[j]` with `j > i` is
already final. From `j = i + 1`, while `j` is not warmer and `j` has a warmer day
of its own, jump `j += ans[j]`. The loop stops in one of two ways:

| why it stopped | meaning | `ans[i]` |
| --- | --- | --- |
| `T[j] > T[i]` | found the warmer day | `j - i` |
| `ans[j] == 0` and `T[j] <= T[i]` | `j` has no warmer day after it; every later day is ≤ `T[j]` ≤ `T[i]`, and every day jumped over was ≤ `T[i]` | 0 |

- **Termination:** each pass adds `ans[j] > 0`, so `j` strictly increases, and
  `j + ans[j]` is always a real day ≤ `n-1`. An increasing integer with an upper
  bound must stop.
- **Complexity:** O(n) time in total (amortized, the same argument as the
  monotonic stack), and O(1) extra space besides the output.
- **Why the loop starts at `n-2`:** the last day's answer is always 0 (already set
  by `[0]*n`). Starting at `n-1` would make `j = n`, which raises `IndexError`.
  `range(n-2, -1, -1)` excludes the stop value, so it ends at 0.

My accepted code:

~~~python
class Solution(object):
    def dailyTemperatures(self, temperatures):
        ls = [0] * len(temperatures)
        for i in range(len(temperatures) - 2, -1, -1):
            j = i + 1
            while temperatures[i] >= temperatures[j] and ls[j] > 0:
                j += ls[j]          # not warmer, but j knows its warmer day: skip the block
            if temperatures[j] > temperatures[i]:
                ls[i] = j - i
            else:
                ls[i] = 0           # redundant (already 0); kept for readability
        return ls
~~~

Trace of the key day in `[73, 74, 75, 71, 69, 72, 76, 73]` → `[1, 1, 4, 2, 1, 1, 0, 0]`:

~~~text
day 2 (75°):  j=3 (71) ✗, ans[3]=2 → j=5 (72) ✗, ans[5]=1 → j=6 (76) ✓ → ans=4
index:   3    4    5    6
temp:   71   69   72   76
         └──jump──►└jump►✓        69 is never checked
~~~

Scanning one day at a time checks 71, 69, 72 and 76 (4 checks). Jumping never
looks at 69, because day 3 already established that nothing before day 5
is warmer than 71.

## Mistakes, in order

| # | What I did | Why it is wrong | Fix |
| --- | --- | --- | --- |
| 1 | Brute force: for each `i`, scan forward | O(n²). A strictly decreasing input makes every scan run to the end → TLE | Need to skip, not scan |
| 2 | Shortcut "if `T[i] == T[i-1]-1`, then `ans[i] = ans[i-1]-1`" | Yesterday (t+1) was looking for something **> t+1**. Today (t) only needs **> t**, and a later day at exactly t+1 counts, but yesterday's search skipped it. `[71,70,71,72]` gives 2 for day 1 instead of 1. It also rarely applies, so the worst case stays O(n²). Also used `is not 0` | Drop the shortcut; compare numbers with `!=` |
| 3 | Branch on today vs yesterday, and limit the scan by `ls[i-1]` | Broke when `ls[i-1] == 0`: the `<` branch returned 0 (`[75,70,72]` → 0, correct 1), and the `==` branch returned **−1** (`[70,70]`) | Handle "yesterday has no answer" separately |
| 4 | Same idea with all branches fixed | **Correct** (matched a reference on 20k random inputs) but still **TLE**: 4.7 s at n = 2×10⁴ on `[100,99,…]`, and 4.8 s on `[n,…,1,n+1]`, where even the bounded branch scans O(n) per day | Not an edge case: the idea itself checks every day one by one |
| 5 | Right to left with jumps, but inside `for j in range(...)`, and every branch `break`s after the first pass | `j += ls[j]` is overwritten by the `for` on the next iteration. One jump, then a guess `ans[j] + (j-i)`, assumes the landing day's warmer day is also warmer than `T[i]`. `[75,71,69,72,73,76]` gave 4 instead of 5 | Use `while` and re-check the condition after every jump |

## Mental model

- **Stop early vs skip over.** A bound taken from yesterday's answer only tells you
  where to **stop**, and you still check every day in between. To skip a block,
  the days in that block must be covered by answers that are already final.
  Those are the answers for the days ahead of you.
- **Fill order follows dependencies.** If `ans[i]` needs `ans[j]` for `j > i`,
  loop right to left (the same rule as choosing a DP fill order). The **search**
  for a day still goes forward; only the order you fill in answers is reversed.
- **Correct but TLE means the idea is the problem.** Adding more branches does
  not change the complexity class. Test candidate shortcuts on adversarial
  inputs first: sorted, reverse-sorted, and reverse-sorted with a spike at the end.
- **The jump chain is a staircase.** From `i+1` the chain visits only days that are
  warmer than every day before them. That staircase is exactly what a monotonic
  stack stores.

## Next step

Rewrite LC 739 with a **monotonic stack** going left to right. Hint: keep the
indices of days still waiting for a warmer day. When a new day is warmer than the
day on top of the stack, that waiting day's answer is found. Then explain why
the stack holds the same staircase that the jump chain visits.

Related: LC 496 (Next Greater Element I), LC 503 (Next Greater Element II, circular),
LC 901 (Online Stock Span), then LC 84 (Largest Rectangle in Histogram) and
LC 42 (Trapping Rain Water).

## Reuse this lesson

When a question asks for the **first later element that is bigger / smaller /
warmer / cheaper**, think next greater element: a monotonic stack, or jumping
over answers that are already final. Before reusing an earlier answer, ask
whether it lets you **skip** a block or only stops a scan you still do element by
element. Background: [stack and queue trade-offs](https://github.com/jameswu8206/Brain-wiki-james/blob/main/Concepts/Scientific%20Computing%20and%20Software/C%20Algorithm%20Patterns%20and%20Data%20Structures.md#stack-and-queue-trade-offs).
Section index: [README](../README.md).

## Evidence

Claude project chat "leetcoding", 2026-12-04. James's code for every attempt was
pasted in the chat; the attempts above are summarized from those pastes. He
reported the final version as accepted on LeetCode, but the submission page was
not seen. Checked on Linux with Python 3:

- Attempt 4 matched a monotonic-stack reference on 20,000 random inputs; timings
  were measured at n = 2×10⁴.
- The counterexamples for attempts 2, 3 and 5 were derived by hand, and attempt 5's
  wrong output was reproduced by running it.
- The final code matched the reference on 20,000 random inputs and on all the
  counterexamples above. At n = 10⁵ it ran in ≤ 0.02 s on decreasing,
  decreasing-plus-hottest-day-last, and random inputs.

The monotonic-stack version has not been written by James yet.
