---
type: experience
status: historical
updated: 2026-12-07
problem: 169
difficulty: Easy
pattern: hash-map counting; Boyer–Moore voting (pair cancellation)
result: solved-with-help
aliases: [LeetCode 169, majority element, majorityElement, Boyer-Moore voting, frequency dict, max key=dict.get]
---
# LC 169: Majority Element

Counting in a dict always works (O(n) memory). The O(1)-memory **Boyer–Moore
vote** works only because the majority appears **more than n/2 times**: cancel
pairs of *different* values, and the majority cannot run out first. Temporary
wrong candidates are fine; only the final one is guaranteed.

## Problem and pattern

Return the element that appears more than ⌊n/2⌋ times; the problem guarantees it
exists.

**Patterns:** frequency counting with a dict (general); Boyer–Moore majority vote
(needs the > n/2 guarantee or a verification pass).

## My approach

Dict version (accepted shape after fixes):

~~~python
def majorityElement(nums):
    lib = {}
    for x in nums:
        if x not in lib:          # test the dict, not lib.keys()
            lib[x] = 1
        else:
            lib[x] += 1
    return max(lib, key=lib.get)  # compare keys by their counts, return the key
~~~

O(n) time, O(n) space. Shorter equivalents: `lib[x] = lib.get(x, 0) + 1`;
`collections.Counter(nums).most_common(1)[0][0]`.

Boyer–Moore, my version:

~~~python
def majorityElement(nums):
    count, candidate = 1, nums[0]
    for x in nums[1:]:
        if x == candidate:
            count += 1
        else:
            count -= 1
            if count == 0:
                candidate = x     # x cancels the last vote AND becomes the new candidate
                count += 1
    return candidate
~~~

Textbook form (the one with the clean proof; learn this one):

~~~python
count, candidate = 0, None
for x in nums:
    if count == 0:
        candidate = x
    count += 1 if x == candidate else -1
return candidate
~~~

O(n) time, O(1) space. Trace on `[2,2,1,1,1,2,2]` (majority 2): count goes
1, 2, 1, 0; then 1 becomes a **temporary** candidate; it is cancelled by the next 2;
2 takes over and ends as candidate.

## Mistakes, in order

| # | What I did | Why it is wrong | Fix |
| --- | --- | --- | --- |
| 1 | `return max(lib)` | `max` over a dict compares the **keys** (the numbers), so it returns the largest number, not the most frequent. `[1,1,2]` → 2. Passes inputs where the majority happens to be the largest value, e.g. `[3,2,3]`. | `max(lib, key=lib.get)` |
| 2 | `if nums[i] not in lib.keys()` with index loop | Works, but `class Solution(object)` is LeetCode's Python 2 template, where `.keys()` builds a list, so `in` is a linear scan and the loop becomes O(n·k). | `x not in lib` (hash lookup); iterate values directly |
| 3 | Doubt: "any new element can become the candidate" | True, and harmless: the candidate means "winning so far", not "the majority". | See mental model |

## Mental model

- **Pair cancellation.** Each `count -= 1` removes one pair of two *different*
  values. At most one element of each pair is the majority value, and there are
  fewer non-majority elements than majority ones, so the majority cannot be fully
  cancelled.
- **Restart view.** Whenever `count` hits 0, that prefix was fully paired off, so
  the majority value is at most half of it, hence still more than half of the
  rest. Forget the prefix; the promise holds again for the remainder.
- **Strictly more than half is required.** `[1,1,2,2]`: the textbook loop ends with
  candidate 1 and count 0, an arbitrary result. Without the guarantee, add a
  second pass that counts the candidate and checks `count * 2 > n`.
- **Dict vs vote.** The dict finds the **mode** for any input; mode ≠ majority
  (`[1,2,3,3]`: mode 3, no majority), so check `lib[ans] * 2 > n` if asked for a
  majority. Ties: `max(..., key=...)` returns the first maximum in iteration order
  (insertion order in Python 3.7+, arbitrary in Python 2).

## Next step

- LC 229 (all elements > n/3): at most 2 can exist, so keep **2 candidates**,
  cancel **triples** of distinct values, then verify both in a second pass
  (generalizes to Misra–Gries: k−1 candidates for > n/k).
- Try to prove my early-takeover variant equals the textbook one, or find where
  they differ in intermediate state (they do: on `[1,2,2]` both end with
  candidate 2 but with different counts).

## Evidence

Claude project chat "leetcoding", 2026-12-07. Code is from the chat. Re-run in
Python 3: `max(lib)` returns 2 on `[1,1,2]` and 3 on `[3,2,3]`; the textbook loop
returns candidate 1, count 0 on `[1,1,2,2]` and 2 on `[2,2,1,1,1,2,2]`. My variant
was checked against the true majority on 200 000 random arrays and **exhaustively
on every array of length 1–12 over 3 values that has a majority (196 230 arrays),
0 wrong**; no proof was written for it. The Python 2 `.keys()` point is from the
language semantics, not measured here. LeetCode submission results were not seen.
