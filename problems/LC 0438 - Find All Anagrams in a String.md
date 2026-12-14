---
type: experience
status: historical
updated: 2026-12-14
problem: 438
difficulty: Medium
pattern: Fixed-size sliding window with a count table
result: solved-with-help
aliases: [LeetCode 438, find all anagrams in a string, findAnagrams, anagram, sliding window, count table, 26-slot array, fixed window]
---
# LC 438: Find All Anagrams in a String

An anagram means **equal letter counts**, not the same set of letters.
Neighbouring windows share `l − 1` characters, so do not rebuild the window:
keep one count table and update it with the single character that **enters**
and the single character that **leaves**. With a fixed alphabet, comparing the
tables costs O(26), so the whole scan is O(n).

## Problem and pattern

Return every start index `i` where `s[i:i+len(p)]` is an anagram of `p`
(`len ≤ 3·10⁴`, lowercase letters).

**Pattern:** fixed-size sliding window. The window state is a count table, and
each step is "add right, remove left". It applies because two neighbouring
windows differ in exactly two characters.

## My approach

Accepted version (correct, but slow on adversarial input):

~~~python
l = len(p); ls = []; prev = False
for i in range(len(s) - l + 1):
    if i > 0 and s[i-1] == s[i+l-1] and prev:   # leaving == entering → still an anagram
        ls.append(i)
        continue
    if sorted(p) == sorted(s[i:i+l]):
        ls.append(i); prev = True
    else:
        prev = False
~~~

The shortcut is valid: if the previous window was an anagram and the character
leaving equals the character entering, the counts are unchanged. Every other
step still sorts the window, so it is O(n · l log l).

## Mistakes, in order

| # | What I did | Why it is wrong | Fix |
| --- | --- | --- | --- |
| 1 | Tested `j in set(window)` for each char of `p` | A set drops counts: `p = "aab"`, window `"abb"` → accepted, but it is not an anagram | Compare counts (dict / 26-slot array), or `sorted` as a first step |
| 2 | Slice `s[i:l+1]` | The end is fixed at `l+1`, so the window does not move with `i` | `s[i:i+l]` |
| 3 | `range(len(s) - l)` | Fencepost: there are `n − l + 1` window starts, so the last one is skipped (`"ab"`, `"ab"` → nothing checked) | `range(len(s) - l + 1)` |
| 4 | `set(...)` rebuilt inside the loop over `p` | O(n · l²) | Build once per window, or better, never rebuild |
| 5 | Shortcut "leaving == entering" with `break` | Exits the whole loop after the first hit: `"abab"`, `"ab"` → `[0]` (correct `[0, 1, 2]`) | `continue` |
| 6 | Shortcut at `i = 0` with `prev = True` | `s[-1]` is the **last** char and no previous window exists: `"cb"`, `"ab"` → `[0]` (correct `[]`) | `prev = False` and `i > 0` guard |
| 7 | Patched the shortcut, kept sorting otherwise | Only helps when the two chars happen to be equal (rare with 26 letters): 58.8 s vs 4.0 ms on n = 30,000, l = 15,000 | Count table updated on **every** step |

## Mental model

~~~
s = c b a e b a b a c d,  p = "abc" (need a:1 b:1 c:1)
window [c b a]     have a1 b1 c1  ✓ 0
slide: +e  −c      have a1 b1 e1  ✗
slide: +b  −b      have a1 b1 e1  ✗          (the case my shortcut caught)
...
~~~

Each slide is two O(1) updates whether or not the two characters are equal. My
shortcut was the special case "+x −x = no change" of this general update.

## Reshape and transfer

- **Wrong model:** recompute each window from scratch (set, then sort), then
  patch one special case. A second patch on the same idea is the README's
  stop-and-reformulate trigger.
- **Reshape:** the window is a running state, `have[r] = have[r−1] + s[r] − s[r−l]`,
  like the running products in 238 or a recursive filter.
- **Fixed alphabet:** comparing two 26-slot tables is O(1), so equality checks
  are cheap. A `matches` counter (how many of 26 letters agree) avoids even that.
- **Transfers to:** LC 567 (permutation in string: same code, return a bool),
  76 (minimum window substring) and 3 (longest substring without repeating
  characters), which are variable-size windows; 239 (sliding window maximum)
  has a different state, a deque.

## Next step

Fill in the count-window skeleton: for each `r`, add `s[r]`; once `r >= l`
remove `s[r - l]`; once `r >= l - 1` and `have == need`, record `r - l + 1`.
Then do LC 567 without looking.

## Evidence

Claude project chat "leetcoding", 2026-12-14. Hint-first: counterexamples for
the set test, index bugs and the `break` / `s[-1]` shortcut bugs, then a
skeleton for the count window. James's sorted + shortcut version passed on
LeetCode. Linux, Python 3: it and a reference count-window version matched a
`Counter` brute force on 20,000 random cases (alphabet `abc`); I reproduced the
two shortcut bugs (`"abab"`, `"ab"` → `[0]`; `"cb"`, `"ab"` → `[0]`). Timing at
n = 30,000, one run: random `a/b` with l = 1000, 2.74 s vs 4.8 ms; random `a–z`
with l = 15,000, 58.8 s vs 4.0 ms. James has not written the count-window
version yet.
