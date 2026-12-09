---
type: experience
status: historical
updated: 2026-12-05
problem: 221
difficulty: Medium
pattern: 2D grid DP; answer anchored at a cell (bottom-right corner)
result: solved-with-help
aliases: [LeetCode 221, maximal square, largest square of ones, grid DP, 2D dynamic programming, bottom-right corner DP, list of lists aliasing]
---
# LC 221: Maximal Square

The reusable lesson: in a DP table, define each cell's value as a quantity
**anchored at that cell** ("the biggest square that *ends* here"), not "the best
answer seen so far". Then one look at three already-final neighbours is enough,
and the global answer is a separate running max.

## Problem and pattern

Given an m × n grid of `"0"`/`"1"` strings, return the **area** of the largest
square that contains only `"1"`.

**Pattern:** 2D DP filled top-left to bottom-right. Every square has exactly one
bottom-right corner, so if each cell knows the biggest square ending at it, the
answer is the max over all cells.

## My approach

1. Brute force over all sizes and windows (attempts 1–2), then a DP after hints.
2. `dp[i][j]` = side of the largest all-1 square whose bottom-right corner is `(i, j)`.
3. Rule: `"0"` → 0; row 0 or column 0 → the cell's own value; otherwise
   `1 + min(up, left, diag)`.
4. Track `max_sq` while filling; return `max_sq * max_sq`.

O(m·n) time, O(m·n) space. Accepted code (James's):

~~~python
class Solution(object):
    def maximalSquare(self, matrix):
        column = len(matrix[0])
        row = len(matrix)
        max_sq = 0
        dp = [[0]*column for i in range(row)]
        for i in range(row):
            for j in range(column):
                if i == 0 or j == 0:
                    dp[i][j] = int(matrix[i][j])
                    if max_sq < dp[i][j]:
                        max_sq = dp[i][j]
                elif int(matrix[i][j]) == 0:
                    dp[i][j] = 0
                else:
                    dp[i][j] = 1 + min(dp[i-1][j], dp[i-1][j-1], dp[i][j-1])
                    if max_sq < dp[i][j]:
                        max_sq = dp[i][j]
        return max_sq * max_sq
~~~

The `elif ... == 0` branch is redundant (dp starts at 0); `max_sq = max(max_sq, dp[i][j])` is shorter.

## Why `1 + min(up, left, diag)`

~~~text
 up (i-1,j)        left (i,j-1)       diag (i-1,j-1)          together
 . U U             . . .              D D .                 D  D/U  U
 . U U             L L .              D D .                 L  all  U
 . . ?             L L ?              . . ?                 L   L   ?
~~~

- **Reachable:** if all three are ≥ k, their k×k squares cover the (k+1)×(k+1)
  square ending at `?` except `?` itself. The new bottom row lies in **left's**
  square, the new right column in **up's**, the far corner only in **diag's**.
  So the "new row and column" are already checked by the neighbours' values.
- **Upper bound:** a k×k ending at `?` contains a (k−1)×(k−1) ending at each
  neighbour, so every neighbour is ≥ k−1. The **smallest** neighbour caps it.
  Example: up=3, left=4, diag=5 → a 5×5 would need up ≥ 4, so dp = 1 + 3 = 4.
- One 2×2 look at **dp numbers** can confirm a square of any size, because each
  number summarizes the area its cell already checked.

## Mistakes, in order

| # | What I did | Why it is wrong | Fix |
| --- | --- | --- | --- |
| 1 | Brute force with `row = len(matrix[0])`, `column = len(matrix)` | Names swapped: `i` looped over the width but indexed rows. Any non-square grid → `IndexError` (LeetCode example 1 is 4×5). | Name by meaning: `m, n = len(matrix), len(matrix[0])` |
| 1b | Summed one column plus one row of the window | Checks an **L shape**, corner counted twice. `[ ["1"] ]` → 0 (count 2 ≠ 1); `[ ["1","1"],["1","0"] ]` → 4 (2+2 = 2²) | Check every cell of the window |
| 2 | Correct full-window brute force | ≈ N⁵/30 cell reads; 8.2 × 10¹⁰ at N = 300. Timed 1.24 s at N = 60 → ≈ 1 h at 300 | Reuse earlier answers: DP |
| 3 | Thought extending to 3×3 still requires checking the new row and column | Those cells sit inside left's and up's squares, already verified | See the coverage picture above |
| 4 | Read dp as "best square anywhere in rows 0..i, cols 0..j" | That quantity never drops, so diag = 5 seemed to force up, left ≥ 4. But neighbours under that definition can all point at one square that does not touch `?` (would give 3 on a grid with no 3×3). Under "ends here", diag = 5 with up = left = 0 is possible | dp = anchored at the cell; "best so far" is the separate `max_sq` |
| 5 | `dp = [ [0]*column]*row` | `*row` makes `row` references to **one** list. While filling row i, `dp[i-1][j-1]` reads this row's j−1 (= left), so the diagonal check vanishes. `[ ["0","1"],["1","1"] ]` → 4 instead of 1; 1 299 of 5 000 random grids wrong, yet LeetCode example 1 still passed | `[ [0]*column for _ in range(row)]` |

## Mental model

- **"Ends here" is the key word.** A cell that is `"0"` always gets 0; a big
  diag says nothing about up or left.
- **Two variables, two roles:** `dp[i][j]` is local (what later cells build on);
  `max_sq` is global (the answer).
- **Fill order makes values final.** A square ending at `(i, j)` lies entirely
  above-left, so its value never changes after being written. Same principle as
  the right-to-left loop in [LC 739](LC%200739%20-%20Daily%20Temperatures.md).
- Along a run of 1s the value grows by **at most +1** per step and resets to 0 on a `"0"`.
- Constraint that does hold: up ≤ diag + 1 and left ≤ diag + 1 (checked on
  20 000 random grids). The formula does not rely on it.

## Next step

1. **O(n) space:** only the previous row is needed. Keep one 1D array plus a
   variable holding the old diagonal value before it is overwritten.
2. **LC 1277 Count Square Submatrices with All Ones:** the same dp table; the
   answer is the **sum** of dp, since a cell with dp = k ends k squares.
3. Other grid DPs with the same fill order: **LC 62** Unique Paths, **LC 64**
   Minimum Path Sum; harder: **LC 85** Maximal Rectangle (histogram + stack).

## Evidence

Claude project chat "leetcoding", 2026-12-05. James reported the final code as
accepted. Re-run in Python 3: attempt 1 crashes on 1×2, 2×1 and 4×5 inputs and
returns 0 / 4 on the two L-shape cases above; attempt 2 timed at N = 20/40/60
(0.007 / 0.17 / 1.24 s) on all-zero grids, the N = 300 figure is extrapolated;
the aliased dp version vs the fixed one against a brute-force checker on 5 000
random grids up to 7×7: 1 299 wrong vs 0 wrong.
