---
type: experience
status: historical
updated: 2026-12-11
problem: 136
difficulty: Easy
pattern: Pair cancellation; set toggle → XOR
result: solved
aliases: [LeetCode 136, single number, XOR trick, pair cancellation, set toggle]
---
# LC 136: Single Number

Every value except one appears **exactly twice**, so pairs can **cancel**. You don't need
to count everything. Adding a value on its first appearance and removing it on the second
leaves only the single value. XOR does the same toggle for each bit inside one `int`,
which gets space down to O(1).

## Problem and pattern

Every element appears twice except one, which appears once. Return that one, in linear
time and **constant extra space**.

**Pattern:** pair cancellation. It applies because of the "exactly twice" guarantee: an
operation where `a ⊕ a = 0`, `a ⊕ 0 = a`, and the order doesn't matter (commutative and
associative) removes every pair, whatever order the pairs come in.

## My approach

Three versions, in the order I wrote them:

~~~python
# 1. Count, then scan for count == 1. O(n) time, O(n) space, two passes.
dic = {}
for i in nums:
    dic[i] = dic.get(i, 0) + 1
for k, v in dic.items():
    if v == 1:
        return k

# 2. Toggle: second appearance deletes the first. O(n) time, O(n) worst-case space.
seen = set()
for i in nums:
    if i in seen:
        seen.remove(i)
    else:
        seen.add(i)
return seen.pop()          # exactly one element is left

# 3. (Next step, not yet written by me) same toggle per bit: O(n) time, O(1) space.
~~~

Version 2 is faster than version 1: it skips the second loop and doesn't store any
counts. Its worst case is still O(n) space. With `[1,2,3,…,1,2,3,…,9]`, every first
appearance comes before any second one, so the set grows to about n/2.

## Mistakes, in order

| # | What I did | Why it is wrong | Fix |
| --- | --- | --- | --- |
| 1 | Counted every value in a dict | Correct, but O(n) space breaks the problem's O(1) requirement; it ignores the "exactly twice" guarantee | Use the guarantee: pairs cancel |
| 2 | Toggled with a dict whose values were always 1, then looped to find `v == 1` | The values carry no information, so a `set` is enough; the second loop is useless because only one key is left | `set` + `seen.pop()` |
| 3 | Asked how to read a set "by index" | A set is a hash table with no order, so it can't be indexed (`TypeError`) | `s.pop()` (removes it), `next(iter(s))` (peek), `(x,) = s` (also checks there is exactly one) |

## Mental model

**Toggle membership.** Each value is either *in* or *out*. Two appearances mean two
flips, which puts it back to *out*. XOR is the same toggle for each bit position:
`x ^= v` flips the bits where `v` has a 1. Pairs flip their bits twice, so after the loop
`x` holds exactly the single value's bits.

Container choice: you need positions → `list`; key → value → `dict` (keeps insertion
order since 3.7, but you still access it by key); membership only → `set` (no order, no
index).

## Reshape and transfer

**Literal model:** "find the element that's different" → count everything.
**Reshaped:** state = the set of values with an odd count so far, updated by a toggle →
packed into the bits of one integer (`x ^= v`).

The same reshape applies to:
- [LC 169](LC%200169%20-%20Majority%20Element.md): **Boyer–Moore** also cancels pairs,
  but pairs of *different* values. The guarantee (> n/2) is what makes the leftover the
  answer.
- LC 268 Missing Number: XOR the indices with the values, and everything except the
  missing number cancels.
- LC 389 Find the Difference: XOR all characters of both strings.
- LC 137 Single Number II (others appear 3 times): XOR no longer cancels them. Count
  each bit **mod 3** instead.
- LC 260 Single Number III (two singles): XOR everything to get `a ^ b`, take any set
  bit (`x & -x`), and split the numbers into two groups by that bit.

## Next step

Write version 3: one `int`, one loop, and the loop body is a single line with a bitwise
operator where `5 ? 5 == 0` and `5 ? 0 == 5`. Then try LC 268 and LC 137.

## Evidence

2026-12-11, Claude chat (leetcoding project). Versions 1 and 2 were accepted on
LeetCode. All three versions (including the XOR reference) matched the known single
value on 20,000 random shuffled cases with Python 3.
