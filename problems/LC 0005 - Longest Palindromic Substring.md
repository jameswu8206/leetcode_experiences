---
type: experience
status: historical
updated: 2026-12-28
problem: 5
difficulty: Medium
pattern: Palindromes: expand around center; interval state
result: solved-with-help
aliases: [LeetCode 5, longest palindromic substring, expand around center, loop exit state]
---
# LC 5: Longest Palindromic Substring

The algorithm was right from the start; the **pointer state at loop exit** was not.
Whichever condition stops the loop, `left` and `right` are each **one step outside**
the palindrome, so the answer is `s[left+1 : right]`.

## Problem and pattern

Return the longest substring of `s` that is a palindrome (any one of them on a tie).

**Pattern:** expand around center, same as
[LC 647](LC%200647%20-%20Palindromic%20Substrings.md). If the inside is a palindrome,
one more layer costs one comparison. If a layer fails, every larger palindrome on that
center fails too.

## My approach

~~~python
def longestPalindrome(self, s: str) -> str:
    def expand(left: int, right: int) -> str:
        while left >= 0 and right < len(s) and s[left] == s[right]:
            left -= 1
            right += 1
        return s[left + 1 : right]  # both pointers are one step outside

    final = ""
    for i in range(len(s)):
        tmp1 = expand(i, i)      # odd length, center = s[i]
        if len(tmp1) > len(final):
            final = tmp1
        tmp2 = expand(i, i + 1)  # even length, center = gap after s[i]
        if len(tmp2) > len(final):
            final = tmp2
    return final
~~~

2n−1 centers, O(n) per expansion: time O(n²), space O(n) for the slices (O(1) extra if
only the start and length are kept).

## Mistakes, in order

| # | What I did | Why it is wrong | Fix |
| --- | --- | --- | --- |
| 1 | Returned `s[left-1:right]` | `left` is already one step too far out; `-1` goes further out. `"cbbd"` → `"cbb"` instead of `"bb"` | Step back in: `s[left+1:right]` |
| 2 | `while left > 0` in the odd loop | Index 0 is never compared, so `left` may stop on an **unchecked** character and no single slice formula fits every exit. `"a"` → `""` | `left >= 0` |
| 3 | Copied the expansion loop for odd and even centers | The copies drifted apart: `> 0` in one, `>= 0` in the other | One `expand(left, right)`; only the start differs |

`"babad"` still returned `"aba"`, by luck: the wrong slice at `i = 3` lands on it.
A negative slice start returns `""` or a wrong piece instead of crashing.

## Mental model

Pointers move only **after** a match, so they always land on the next unconfirmed
position:

~~~text
"cabbad", expand(2, 3):   c  a  b  b  a  d
                          L              R     c != d, stop: L=0, R=5
                             [ s[1:5] ]        = "abba"
~~~

Mismatch or boundary, the exit state is the same: last confirmed = `left+1 .. right-1`.
Python's exclusive end already does the `-1` on the right. Length without slicing:
`right - left - 1`. This rule depends on the guard being `left >= 0`.

## Reshape and transfer

**Wrong model:** guess the `+1` / `-1` in the slice.
**Reshaped:** first finish the sentence "when the loop exits, `left` points to ___"
(here: the first position not confirmed), then write the slice.

The same sentence settles:
- Binary search: return `lo` or `lo - 1`
  ([LC 34](LC%200034%20-%20Find%20First%20and%20Last%20Position%20of%20Element%20in%20Sorted%20Array.md)).
- Sliding window: `right - left` or `right - left + 1`.
- LC 516 (subsequence) does not transfer: gaps are allowed, so a mismatch does not end
  the search. It needs interval DP.

## Next step

Keep only `(start, length)` and slice once at the end. Then LC 516 and 131.

## Evidence

Solved 2026-12-27; reviewed 2026-12-28, Claude chat (leetcoding project). The final
code matched a brute force on 20,000 random strings (length 1–14, up to 3 letters) with
Python 3; the first version was wrong on `"a"` and `"cbbd"`. The LeetCode verdict was
not shown in the chat.
