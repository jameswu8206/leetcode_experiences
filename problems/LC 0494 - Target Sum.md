---
type: experience
status: historical
updated: 2026-12-14
problem: 494
difficulty: Medium
pattern: Counting DP over states, layer by layer (dict sum → ways)
result: solved-with-help
aliases: [LeetCode 494, target sum, findTargetSumWays, plus minus signs, sum to ways, dict DP, level buffer, subset sum reduction]
---
# LC 494: Target Sum

Branching every number into `+x` / `-x` is right, but many branches land on the
**same sum**. Merge them: keep `{sum: number of ways}` per layer, so each layer
costs O(distinct sums) and not O(2ⁿ). A layer-by-layer update needs **two
buffers**. Read all of `level`, write every child into `nxt`, and swap only
after the layer is complete.

## Problem and pattern

Put `+` or `-` in front of every number in `nums` and count the assignments
whose total is `target`. `n ≤ 20`, `sum(nums) ≤ 1000`.

**Pattern:** counting DP over states, layer by layer. One layer per number
(decision); the state is the running sum, and the value is how many sign
choices reach it. It applies because what happens later depends only on the
**current sum**, not on which signs produced it.

## My approach

Final accepted version:

~~~python
def findTargetSumWays(self, nums, target):
    level = {0: 1}                          # no numbers yet: sum 0, 1 way (choose nothing)
    for i in nums:
        nxt = {}
        for k, v in level.items():          # k = a sum, v = paths that reach it
            nxt[k + i] = nxt.get(k + i, 0) + v   # all v paths take +i
            nxt[k - i] = nxt.get(k - i, 0) + v   # all v paths take -i
        level = nxt                         # swap after the whole layer
    return level.get(target, 0)
~~~

**Why it's correct:** each key stands for a merged group of paths, and `v`
counts them. The group moves together because the future only sees the sum.
`{0: 1}` is the base case: there is one way to choose nothing. With `{0: 0}`,
every count would stay 0.

**Cost:** O(n · S) time and O(S) space, where S = number of distinct sums
≤ 2·sum + 1. The list version is O(2ⁿ) in both.

## Mistakes, in order

| # | What I did | Why it is wrong | Fix |
| --- | --- | --- | --- |
| 1 | List of all sums; inside `for j in final:` did `tmp = []`, appended `j±i`, then `final = tmp` | The buffer is reset and swapped **per node**, so each `j` overwrites the children of the `j` before it and only the last node's children survive. `[1,1,1,1,1]`, 3 → 0 (correct 5) | One `nxt` per **layer**, created before the inner loop and swapped after it |
| 2 | Fixed list version (passes, n ≤ 20) | Correct, but O(2ⁿ): it stores every path even though many share a sum | Merge equal sums: `{sum: ways}` |
| 3 | Didn't understand the dict / `defaultdict` version | Two new tools at once: `.items()` / `.get(k, 0)`, and the `defaultdict(int)` shortcut | Plain dict first (`nxt.get(k, 0) + v`); `defaultdict(int)` just makes missing keys start at 0 |

Side note: in Python, `for j in final:` keeps iterating the **old** list object
even after `final` is rebound, which is why mistake 1 ran without crashing.

## Mental model

~~~
nums = [1, 1]
list (paths):  [0] → [1, -1] → [2, 0, 0, -2]          0 stored twice
dict (states): {0:1} → {1:1, -1:1} → {2:1, 0:2, -2:1}  0 stored once, count 2
~~~

A dict layer is a **histogram of sums**; a list layer is the raw sample.
Adding `v`, not 1, is what keeps the counts right after merging.

Reusable template:

~~~
cur = {start: 1}
for each decision:
    nxt = {}
    for state, ways in cur.items():
        for each choice:
            nxt[next_state] += ways
    cur = nxt
answer = cur[goal]
~~~

## Reshape and transfer

- **Wrong model:** enumerate every path (tree of 2ⁿ leaves), and update the
  layer in place as I go.
- **Reshape:** state = running sum, value = number of ways; two buffers per
  layer. This is the same "merge paths that reach the same state" step that
  turns brute-force recursion into DP.
- **Same level-boundary bug as LC 322:** there, `step += 1` ran per node, not
  per round. Here, the buffer reset and swap ran per node. Per-layer work
  belongs outside the per-node loop.
- **Transfers to:** LC 70 / 746 (stairs), 518 (Coin Change II), 1155 (dice
  roll sum: same template, choices 1..k), 688 (knight probability: add
  probability, not counts), 416 (partition equal subset sum: boolean version).

## Next step

Algebraic reshape: let P = sum of the `+` numbers and N = sum of the `-`
numbers. Then P − N = target and P + N = total, so P = (target + total) / 2.
The problem becomes "count subsets with sum P", a 0/1 knapsack count with a 1D
array. Hint: decide when (target + total) is impossible, and in which direction
the inner loop must run so that each number is used at most once. Then do LC
416 and 518.

## Evidence

Claude project chat "leetcoding", 2026-12-14. Hint-first: per-step trace of the
buggy list version, two-buffer fix, then the dict version explained via plain
`.get` before `defaultdict`. James's dict version passed on LeetCode ("now is
faster"). Linux, Python 3: the list and dict versions matched an
`itertools.product` brute force on 2,000 random cases (n ≤ 10, values 0–6); the
buggy version gave 0 on `[1,1,1,1,1]`, 3 (correct 5). Timing for n = 20 random
values 0–1000, one run: list 122 ms, dict 6.8 ms. The subset-sum version was
not written yet.
