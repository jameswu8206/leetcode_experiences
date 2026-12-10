---
type: experience
status: historical
updated: 2026-12-10
problem: 139
difficulty: Medium
pattern: 1D DP over prefixes; reachability over cut positions
result: solved-with-help
aliases: [LeetCode 139, word break, wordBreak, segmentation DP, reachable cuts, stepping stones, sentinel ok[0], fencepost]
---
# LC 139: Word Break

Don't count pieces and don't commit to a split. Record **every cut position you
can reach**: `ok[i]` = "the first `i` letters can be split into words". A word is
a jump from a reachable cut to a later cut; the answer is whether the last cut is
reachable.

## Problem and pattern

Can `s` be split into a sequence of dictionary words (reuse allowed)?
`len(s) ≤ 300`, word length ≤ 20.

**Pattern: 1D DP over prefixes**, equivalently **graph reachability**: the cuts
0..n are nodes, each word `s[j:i]` is a forward edge `j → i`.

## My approach

~~~python
def wordBreak(self, s, wordDict):
    words = set(wordDict)
    n = len(s)
    ok = [False] * (n + 1)          # n letters → n+1 cuts
    ok[0] = True                    # sentinel: empty prefix is split
    for i in range(1, n + 1):
        for j in range(i - 1, -1, -1):
            if ok[j] and s[j:i] in words:
                ok[i] = True
                break               # one valid jump is enough
    return ok[n]
~~~

Fill left to right because `ok[i]` only depends on smaller `j`. O(n²) pairs,
each with an O(L) slice/hash, so O(n²·L) time, O(n) space. Reuse is automatic
(each step only asks "is this piece a word?"); overlaps are impossible (a word
can only start at a reachable cut).

## Mistakes, in order

| # | What I did | Why it is wrong | Fix |
| --- | --- | --- | --- |
| 1 | Summed `len(w)` for every word that occurs in `s`, compared with `len(s)` | Ignores position and repetition: `"applepenapple"`/`["apple","pen"]` → 8 ≠ 13 (False, should be True); `"abcd"`/`["ab","bc"]` → 4 (True, should be False) | Model the cuts, not a length inventory |
| 2 | One cursor `i`, jump to the first word found (greedy) | A jump can't be undone: `"cars"`/`["car","ca","rs"]` takes `car`, stuck on `s`; `"aaaaaaa"`/`["aaaa","aaa"]` goes 3 → 6, stuck | Keep **all** reachable cuts in `ok` |
| 3 | `ok = [False]*len(s)`, `i in range(len(s))`, `return ok[-1]` | Fencepost: n letters have n+1 cuts; `ok[-1]` asked about `s` minus its last letter (`"leetcode"` → False). `"cars"` passed by luck | Size `n+1`, `i` up to `n` |
| 4 | Reasoning: scan `j` backwards, "the closest T already works" | The closest reachable cut needs a matching word too: `"aaab"`/`["a","aab"]` needs `j = 1`, not `j = 3`. My code had no `break`, so it checked every `j` anyway and was correct | Stop at the first `j` with `ok[j] and s[j:i] in words`; order is free |

Also tried: `ok` of length n with `ok[i]` = "`s[:i+1]` splits". Correct, but the
start cut has no slot, so it needs a special `s[:i+1] in words` case and
`s[j+1:i+1]` slicing. The `n+1` sentinel removes both.

## Mental model

~~~
s =    c   a   r   s
cut: 0   1   2   3   4
ok:  T   F   T   T   T
     0 →"ca"→ 2 →"rs"→ 4   ✓
     0 →"car"→ 3  (reachable, but no word starts at 3: dead end)
~~~

Stepping stones: `ok[i]` = "can I stand on stone i?". Don't choose a jump;
record every stone you can land on.

## Reshape and transfer

- **Wrong model:** an inventory (do the pieces add up?), then a single path
  (commit at each word).
- **Reshape:** a per-position state `ok[i]` over prefixes, with a sentinel
  `ok[0] = True`; transition = "some earlier reachable cut plus one word".
- **Sentinel = dummy head** (LC 148): an extra slot for the empty state makes the
  first step look like every other step. DP tables are usually size `n+1`.
- **Transfers to:** LC 198 (one fact per prefix, don't decide forward), 140 (all
  splits: same DP + backtracking), 132 (min cuts), 91 (decode ways: count jumps
  instead of OR), 322 (coin change: min jumps), 55/45 (jump game), BFS over
  positions.

## Next step

Bound the inner loop by the longest word: `j` from `i-1` down to
`max(0, i - maxlen)` → O(n·maxlen) checks. Then LC 140 (return all
segmentations) and LC 91.

## Evidence

Claude project chat "leetcoding", 2026-12-10. James pasted five versions; the
last (`n+1` list, backward `j`, no `break`) was the accepted logic. Linux,
Python 3: it matched the reference on 50,000 random cases (alphabet `ab`, s
length 1–9, 1–4 words); the length-n variant also matched on 50,000; stopping at
the closest reachable cut returned False on `"aaab"`/`["a","aab"]` (correct:
True). The counterexamples for mistakes 1–3 were traced by hand. The `maxlen`
version has not been written yet.
