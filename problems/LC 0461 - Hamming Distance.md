---
type: experience
status: historical
updated: 2026-12-14
problem: 461
difficulty: Easy
pattern: Bit manipulation; XOR marks differing bits, then popcount
result: solved
aliases: [LeetCode 461, hamming distance, hammingDistance, XOR, popcount, bit_count, Brian Kernighan, n & (n-1)]
---
# LC 461: Hamming Distance

"Positions where two numbers differ" is exactly what XOR computes. So the
answer is the number of 1-bits in `x ^ y`. No lists or per-bit comparison are
needed.

## Problem and pattern

Count the bit positions where `x` and `y` differ (`0 ≤ x, y < 2³¹`).

**Pattern:** XOR + popcount. XOR gives 1 where bits differ and 0 where they
match, so it turns a position-by-position comparison into a single integer.

## My approach

First attempt (one shot, passed): extract the bits of both numbers with `% 2` /
`// 2` into two lists, compare them index by index, then add the length
difference.

~~~python
while x != 0 or y != 0:        # runs until both are 0 → shorter one padded with 0s
    ls1.append(x % 2); ls2.append(y % 2)
    x //= 2; y //= 2
# compare ls1[i] != ls2[i] ...; then count += |l1 - l2|   (always 0)
~~~

Idiomatic version:

~~~python
def hammingDistance(self, x, y):
    return (x ^ y).bit_count()        # Python 3.10+; or bin(x ^ y).count('1')
~~~

By hand (Brian Kernighan), one iteration per 1-bit:

~~~python
n, count = x ^ y, 0
while n:
    n &= n - 1        # clears the lowest 1-bit
    count += 1
~~~

O(number of bits) for the first two, O(number of 1-bits) for Kernighan; O(1) space.

## Mistakes, in order

| # | What I did | Why it is wrong | Fix |
| --- | --- | --- | --- |
| 1 | Stored the bits in two lists, then compared | Correct, but extra O(bits) memory for a comparison that can happen as the bits are extracted | Compare `x % 2 != y % 2` inside the loop, or XOR |
| 2 | Added `l1 - l2` for "unequal lengths" | Dead code: both lists grow in the same loop, so `l1 == l2` always holds. The logic was also wrong: it treats every extra bit as a difference, but an extra `0` against an implicit `0` is not one | Trust the `or` loop condition; it already pads with 0s |

## Mental model

~~~
x = 1  → 0001
y = 4  → 0100
x ^ y  → 0101   two 1s → distance 2
~~~

`% 2` is `& 1`, and `// 2` is `>> 1`. An int is a bit array, and XOR is a
vectorised `!=` across all positions.

`n & (n - 1)`: subtracting 1 flips the lowest 1-bit and all the 0s below it,
so the AND clears exactly that bit.

## Reshape and transfer

- **Wrong model:** convert to arrays, then compare elementwise (array habit).
- **Reshape:** treat the int as the array. "Compare position by position" →
  XOR → count the 1s.
- **Transfers to:** LC 191 (number of 1 bits: Kernighan), 338 (counting bits:
  `bits[i] = bits[i >> 1] + (i & 1)`, a DP over bits), 136 (XOR cancels pairs),
  477 (total Hamming distance: count per bit position, ones × zeros), 190
  (reverse bits).

## Next step

LC 477 Total Hamming Distance. Comparing every pair with XOR is O(n²) and
TLEs. Hint: handle one bit position at a time. If k numbers have a 1 there,
how many pairs differ at that bit? Then do LC 338 without `bit_count`.

## Evidence

Claude project chat "leetcoding", 2026-12-14. James's list version passed on
LeetCode on the first submission. Linux, Python 3: his version, the Kernighan
loop, `bin().count('1')` and `int.bit_count` matched on 100,000 random pairs
in [0, 2³¹), with an assert confirming `l1 == l2` on every one.
