---
type: experience
status: historical
updated: 2026-12-24
problem: 17
difficulty: Medium
pattern: Cartesian product, layer by layer; base = one empty string
result: solved-with-help
aliases: [LeetCode 17, letter combinations, letterCombinations, phone number, cartesian product, layer by layer, backtracking, empty string base case]
---
# LC 17: Letter Combinations of a Phone Number

Build all combinations one digit at a time from the list of partial strings. The
list must start as `[""]` (one empty combination), not `[]` (no combinations).

## Problem and pattern

Given digits 2–9, return every string made by taking one letter per digit.

**Pattern:** Cartesian product built in layers. Each new layer needs only the
previous layer and the current digit's letters.

## My approach

~~~python
def letterCombinations(self, digits):
    # phone = {"2": ["a","b","c"], ...}
    ls = [""]
    for i in digits:
        nxt = []
        for j in phone[i]:
            for k in ls:
                nxt.append(k + j)
        ls = nxt
    return ls
~~~

With n digits there are up to 4ⁿ strings of length n: O(n·4ⁿ) time and output.

## Mistakes, in order

| # | What I did | Why it is wrong | Fix |
| --- | --- | --- | --- |
| 1 | Collected every digit's letters in `combo` first, then got stuck combining them | Needs one nested loop per digit, and the number of digits varies | Fold in one digit at a time |
| 2 | `combo = [[None]*len(digits)]` | A list holding one list, so `combo[1]` raises `IndexError` | `[None]*n`, or no `combo` at all |
| 3 | Started with `ls = []` | `for k in ls` runs 0 times, so `nxt` is empty in every layer and the result is `[]` | `ls = [""]` |

## Mental model

~~~
start [""]  →  "2": a b c  →  "3": ad bd cd ae be ce af bf cf
count   1   →  1*3 = 3     →  3*3 = 9
start [] :  0   →  0*3 = 0  →  0*3 = 0
~~~

Layer sizes multiply, so the base must be **1**, the identity of multiplication.
`""` is also the identity of `+` on strings, so it adds nothing to the result.

## Reshape and transfer

- **Overcomplicated model:** gather all the lists, then combine them at once.
- **Reshape:** `state[k+1] = f(state[k], digit[k])`, state = all partial strings.
- **Same base case:** 494 and 437 use `{0: 1}`, 139 uses `ok[0] = True`: one way
  to have chosen nothing.
- **Transfers to:** 78 (Subsets: start `[[]]`, each item is taken or skipped),
  22 (Generate Parentheses), 46 (Permutations).

## Review, 2026-12-24: solved with no hints

Same layer idea, with a different base: seed `ls` with the first digit's letters, then
fold in `digits[1:]`.

~~~python
ls = []
for i in phone[digits[0]]:
    ls.append(i)
for i in digits[1:]:
    tmp = []
    for j in ls:
        for k in phone[i]:
            tmp.append(j + k)
    ls = tmp
return ls
~~~

- None of the three December 16 mistakes came back.
- Seeding by hand is step 1 of the `[""]` version unrolled: `"" + letter`. `[""]` needs
  no separate first loop and no `digits[0]`, which raises `IndexError` on `""`.
- Partials outside, letters inside gives dictionary order (`ad, ae, af, bd, ...`).

## Next step

Backtracking version: one partial string, recurse on digit index `i`, record it
when `i == len(digits)`. It keeps O(n) working state instead of a whole layer.
Then 78 and 46.

## Evidence

Claude project chat "leetcoding", 2026-12-16. James reported that the final
version worked. The layer skeleton and a hint about `[""]` came from review.
Python 3: it matched `itertools.product` for all 4,680 digit strings of length
1–4, and starting from `[]` returned `[]` for all of them. For `digits = ""` it returns `[""]`;
add `if not digits: return []` if empty input is allowed.

Review, same project chat, 2026-12-24: one pasted version, no hints. Python 3: it matched
`itertools.product`, order included, on the same 4,680 digit strings.
