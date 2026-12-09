---
type: experience
status: historical
updated: 2026-12-09
problem: 152
difficulty: Medium
pattern: prefix / suffix aggregate with reset at zero
result: solved-with-help
aliases: [LeetCode 152, maximum product subarray, maxProduct, prefix suffix product, two-sweep, reset at zero]
---
# LC 152: Maximum Product Subarray

With integers (|x| ≥ 1 apart from 0), a longer zero-free run never shrinks
in absolute value, so only **zeros** and the **sign** matter. Every candidate
answer is a **prefix or suffix** of a zero-free block. Take the max of the running
product in both directions and reset after each 0. You never need to locate a
negative.

## Problem and pattern

Return the largest product of a non-empty contiguous subarray. Values can be
negative or 0, and the answer can be negative (`[-2]` → -2).

**Reasoning (my idea, refined in chat):** split at zeros. Within a block:
- an **even** number of negatives means the whole block is best;
- an **odd** number means you must drop one negative from an end. The best
  choice is either everything **before the last negative** (a prefix) or
  everything **after the first negative** (a suffix).

Dropping from both ends only shrinks |product|, so prefixes and suffixes cover
every case. This is the [LC 238](LC%200238%20-%20Product%20of%20Array%20Except%20Self.md)
two-sweep template, with a reset at 0 and a running max in place of storing
everything.

## My approach

Accepted code. O(n) time, O(1) space:

~~~python
class Solution(object):
    def maxProduct(self, nums):
        best = nums[0]                 # not 0: the answer can be negative
        prod = 1
        for x in nums:                 # left → right: every prefix of every block
            if x == 0:
                if best < 0:
                    best = 0           # the zero itself is a candidate
                prod = 1               # start a new block
                continue
            prod *= x
            if prod > best:
                best = prod
        prod = 1
        for x in reversed(nums):       # right → left: every suffix of every block
            if x == 0:
                if best < 0:
                    best = 0
                prod = 1
                continue
            prod *= x
            if prod > best:
                best = prod
        return best
~~~

Trace for `[2, -5, -2, -4, 3]` (one block, three negatives, so odd):

~~~text
left→right prefixes : 2, -10, 20, -80, -240        best 20
right→left suffixes : 3, -12, 24, -120, -240       best 24  ← after the first negative
~~~

Equivalent form: `prod *= x; best = max(best, prod); if prod == 0: prod = 1`.
This updates `best` *before* resetting, so the 0 is counted with no special case.

## Mistakes, in order

| # | What I did | Why it is wrong | Fix |
| --- | --- | --- | --- |
| 1 | Multiply positives and reset on any non-positive, with `final = 0` | Negatives can pair to make a positive (`[-2,3,-4]` → 24). The last run was never appended (`[2,3]` → 0). A negative answer is impossible with `final = 0` (`[-2]`) | Handle sign, not just positives; start from `nums[0]` |
| 2 | Split at zeros, count negatives per block, compute the two halves by hand (0/8 tests passed) | `start = i` stored the **value**, not the index (`range(-2, 3)` wraps negative indices → 72). The last element was never multiplied in. `zero_pos[i-1]` was wrong for the first and last blocks (IndexError). `neg_section[j]` was indexed by element instead of block. The second half included the first negative. A single-negative block gave the empty product 1 | Don't patch: change the formulation so the indices disappear |
| 3 | Two sweeps, with a reset at 0 | Correct | — |

## Mental model

- **If an approach needs many hand-managed indices, look for a formulation that
  removes them.** Here, "before the last / after the first negative" is just a
  prefix and a suffix. A running max checks them all for free, so `start`,
  `end`, `zero_pos` and the negative counts all go away.
- **Zero means reset, not split.** Resetting the running value makes each block
  start fresh without storing block boundaries. Remember that the 0 itself is a
  candidate.
- **The empty product is 1, and it is not a valid answer.** Any "halves" approach
  must not return a product of zero elements.

## Next step

The one-pass alternative: carry **max ending here** and **min ending here**. At
each `x`, the new max is the largest of `x`, `x·max` and `x·min`, because a
negative turns the most negative product into the largest. Write it, then
explain why both values must be computed from the *old* pair (use a temporary).
Related: LC 53 (Maximum Subarray, Kadane), LC 918 (circular), LC 1567 (longest
subarray with positive product).

## Evidence

Claude project chat "leetcoding", 2026-12-08 to 2026-12-09. James pasted all
three versions. He reported the final one as "finally", but the submission page
was not seen. Checked on Linux with Python 3:

- Attempt 2 was run against brute force on 8 inputs: 0/8 correct. The table
  values above are the actual outputs.
- The final code matched brute force on 20,000 random arrays (length 1–9, values
  −4..4, zeros included) and on the 8 inputs. At n = 2×10⁴ it ran in 0.0015 s.

The max/min one-pass version has not been written yet.
