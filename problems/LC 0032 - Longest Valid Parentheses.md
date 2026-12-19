---
type: experience
status: historical
updated: 2026-12-19
problem: 32
difficulty: Hard
pattern: Stack of unmatched indices (top = nearest wall)
result: solved-with-help
aliases: [LeetCode 32, longest valid parentheses, parentheses stack, sentinel -1, nearest wall, unmatched index stack]
---
# LC 32: Longest Valid Parentheses

Don't measure from your partner `(`. Measure from the **nearest wall**: the
closest bracket on the left that is still unmatched. Matched pairs are popped,
so they stop blocking, and neighbouring valid blocks glue together without any
extra work. The stack top *is* that wall, and `i - top` needs no `+1`.

## Problem and pattern

Given a string of `(` and `)`, return the length of the longest valid
(well-formed) substring. O(n).

**Pattern:** a stack of indices where only blockers remain. A valid substring can't
cross a bracket that never gets matched, so the answer at `i` is the distance
to the nearest blocker on the left.

## My approach

~~~python
def longestValidParentheses(self, s):
    best = 0
    stack = [-1]                 # -1 = imaginary wall before index 0
    for i in range(len(s)):
        if s[i] == "(":
            stack.append(i)      # open '(' : temporary wall until matched
        else:
            stack.pop()          # matched → partner removed (no longer blocks)
                                 # unmatched → this pops the wall itself
            if not stack:
                stack.append(i)  # unmatched ')' : permanent new wall
            else:
                best = max(best, i - stack[-1])
                # top = nearest wall, OUTSIDE the run → no +1
                # matched pairs are gone → glued blocks included
    return best
~~~

Stack contents: one bottom wall (`-1` or the last unmatched `)`) plus the
`(` still waiting for a match. Each index is pushed and popped at most once:
O(n) time, O(n) space.

## Mistakes, in order

| # | What I did | Why it is wrong | Fix |
| --- | --- | --- | --- |
| 1 | `i == ")"`, `unclosed[i] == False` | Index compared with a char; `==` instead of `=` | `s[i] == ")"`; assignment |
| 2 | Walk `j` back from each `)` to find the partner, length `i - j` | O(n²), and the length of one pair block misses glued blocks: `"()(())"` gives 4, correct 6 | Measure to the nearest wall, not the partner |
| 3 | Stack without a sentinel | First `)` pops an empty stack → `IndexError` (`")()"`) | Start with `stack = [-1]` |
| 4 | `count = i - wall` from the **popped** `(` | Off by one (`"()"` → 1); the popped partner is inside the run | Measure from the **new top** |
| 5 | Glued blocks by hand with `best_idx` | Only glues onto the *best* block: `"(())(()()()"` → 4, correct 6. Extra state patching the wrong model | Delete it; popping pairs already glues |
| 6 | Checked `not stack` **before** `pop()` | Never true (the wall is always there); the pop empties it, then `stack[-1]` crashes (`")"`) | Pop first, then check empty |

## Mental model

~~~
s:      )  (  )  (  )  )  (
        █              █  █      walls (never matched)
           └────────┘            valid run = i − wall = 4

"()()"   stack: [-1] → [-1,0] → [-1] (len 2) → [-1,2] → [-1] (len 4)
         the first pair was popped, so nothing blocks between -1 and 3
~~~

- **Paired → popped**: it stops blocking, as if it had never been there.
- **Unpaired → wall**: an unmatched `)` is permanent (replaces the bottom);
  an open `(` blocks only until a later `)` pops it.
- **Empty after the pop** = I popped the wall itself, so this `)` had no partner
  and becomes the new wall.
- `i - wall` vs `i - partner + 1`: equal when nothing is glued on; the
  difference is exactly the glued blocks.

## Reshape and transfer

- **Model to avoid:** "find my partner, measure the pair, then stitch blocks
  together", which leads to more and more extra state (`best_idx`, per-block ends).
- **Reshape:** state = stack of blockers only; answer at `i` = `i - nearest blocker`.
  Deleting matched pairs is what glues the blocks together.
- **Trigger to remember:** adding state to stitch pieces back together → check
  whether the structure you already have holds it (here the stack top was the left edge).
- **Transfers to:** 20 (same push/pop, yes/no only), 84 (top = nearest shorter
  bar, width `i - stack[-1] - 1`), 739 / 496 / 503 (monotonic stack, nearest
  boundary), 1249 (remove the unmatched indices left on the stack).

## Next step

- DP version as a hint: `dp[i]` = length of the valid run ending at `i`; for a `)`,
  look at the index just before the run that ends at `i-1`, and add the run before that.
- O(1)-space version: two counter sweeps (left→right resets when `)` > `(`,
  right→left resets when `(` > `)`).
- Re-solve the stack version from a blank editor in 1 day and 3 days; then 84.

## Evidence

Claude project chat "leetcoding", 2026-12-19. Hints and hand traces (walls,
sentinel, pop-then-check); James wrote every version and reported the final one
accepted. Python 3: matched an all-substrings brute force on 20,000 random
strings (length 0–14); traces `"()(())"` → 6, `")()())"` → 4, `"(()"` → 2,
`"(())(()()()"` → 6, `"())(()"` → 2.
