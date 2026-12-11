---
type: experience
status: historical
updated: 2026-12-11
problem: 647
difficulty: Medium
pattern: Palindromes: expand around center; interval state
result: solved-with-help
aliases: [LeetCode 647, palindromic substrings, expand around center, palindrome count, interval DP]
---
# LC 647: Palindromic Substrings

Whether a substring is a palindrome depends on **both of its ends**, so the state has to
be an **interval** `(l, r)`, not a prefix index `i`. A running total like House Robber's
loses the shape of the string. Every palindrome has a **center**: there are `2n − 1`
centers, and you expand from each one while the two ends match, counting +1 per step.

## Problem and pattern

Count all substrings of `s` that are palindromes. Substrings at different positions
count separately, so `"aaa"` → 6.

**Pattern:** expand around center. It applies because
`s[l..r]` is a palindrome ⇔ `s[l] == s[r]` and `s[l+1..r-1]` is a palindrome. A
palindrome grows outward from its middle, one matching pair at a time.

## My approach

~~~python
def countSubstrings(self, s: str) -> int:
    def expand(l: int, r: int) -> int:
        count = 0
        while l >= 0 and r < len(s) and s[l] == s[r]:   # bounds first, read last
            count += 1
            l -= 1
            r += 1
        return count

    total = 0
    for i in range(len(s)):
        total += expand(i, i)      # odd length, center = s[i]
        total += expand(i, i + 1)  # even length, center = gap after s[i]
    return total
~~~

Each successful step is exactly one new palindrome (the current window). Time O(n²),
space O(1). The 2D DP over `(l, r)` is also O(n²) but needs O(n²) space.

## Mistakes, in order

| # | What I did | Why it is wrong | Fix |
| --- | --- | --- | --- |
| 1 | Planned `accumulated + current`, like House Robber | A prefix count doesn't determine how many new palindromes end at `i`: `"abc"` and `"bca"` both have 3, but adding `a` gives +1 vs +2 (`a`, `aa`) | The state is the interval `(l, r)`, or a center |
| 2 | Recursive `expand` that compared `s[l] == s[r]` before any bounds check | `expand(n-1, n)` reads `s[n]` → `IndexError`; my `l>0 and r<len(s)-1` only guarded the *next* call | Put the bounds in the loop guard: `while l >= 0 and r < len(s) and s[l] == s[r]` |
| 3 | Counted in a shared `self.accumulated` **and** returned it into `total +=` | Returned the running total, so each count was added again (`"aaa"` → 7 before the crash, instead of 6) | Local `count` inside `expand`; only the caller adds them up |

## Mental model

**Short-circuit guard:** in `A and B and C`, Python only evaluates `C` if `A` and `B` are
True. Put the cheap checks that make it safe first and the risky read (`s[l]`) last.
Then every edge case (center at the boundary, even center after the last character,
length-1 string) just means the loop runs 0 times, with no separate `if` branches.

**Pure helper:** a helper either returns its result or changes shared state, never both
for the same quantity.

## Reshape and transfer

**Literal model:** scan left to right with one running number (prefix DP).
**Reshaped:** the property depends on two ends → the state is an interval → grow it
from the center outward. The update is "both ends match → +1, move both pointers out."

The same reshape applies to:
- LC 5 Longest Palindromic Substring: the same `expand`, but track the longest length
  and start instead of a count.
- LC 516 Longest Palindromic Subsequence: interval DP `dp[l][r]` (not contiguous, so no
  center expansion).
- LC 131 Palindrome Partitioning: precompute `isPal[l][r]` once, then backtrack.
- Contrast with [LC 198](LC%200198%20-%20House%20Robber.md): prefix DP works when
  the future only needs a small summary of the past (was the last house robbed?).
  Check that first.

## Next step

Do LC 5 with the same helper, without looking. Then write the 2D DP version of 647
(fill `dp[l][r]` by increasing length, so `dp[l+1][r-1]` is already final) to see the
two formulations side by side. Manacher's algorithm (O(n)) is optional.

## Evidence

2026-12-11, Claude chat (leetcoding project). The final code matched a brute-force
O(n³) palindrome count on 20,000 random strings over `{a,b}` and `{a,b,c}`, length 1–14,
with Python 3. I didn't see the LeetCode verdict for the final version.
