---
type: experience
status: historical
updated: 2026-12-08
problem: 238
difficulty: Medium
pattern: prefix / suffix aggregate (exclusive running product from both sides)
result: solved
aliases: [LeetCode 238, product of array except self, productExceptSelf, prefix product, suffix product, exclusive prefix, everything except i]
---
# LC 238: Product of Array Except Self

For "aggregate of everything **except i**", split it into **everything left of i**
× **everything right of i**. Build each side as a **running value**: each step
reuses the previous one, so it costs O(1) per element. A constant number of
linear passes is still O(n), because passes **add** while nested loops
**multiply**.

## Problem and pattern

Return `ans[i]` = product of every `nums[j]` with `j ≠ i`. You may not use
division, and the target is O(n). Constraint: `-30 ≤ nums[i] ≤ 30`.

**Pattern: prefix / suffix aggregate.** `ans[i] = left[i] × right[i]`, where
`left[i] = nums[0]·…·nums[i-1]` and `right[i] = nums[i+1]·…·nums[n-1]`. The
key step is `left[i+1] = left[i] × nums[i]`, which turns each prefix into
one multiply.

## My approach

**Version 1 (my own): cache by value.** I recomputed the product for each `i`,
but cached it by `nums[i]`. This is valid because the product of everything
except `i` depends only on the multiset with one copy of `nums[i]` removed, so
equal values get equal answers. The cost is **O(D·n)** with D = number of distinct
values. It is O(n) **only because** the ±30 bound gives D ≤ 61. With all values
distinct, it becomes O(n²). I noticed this myself: I needed something reusable
instead of rebuilding the product each time.

**Version 2 (my own, after the hint): inclusive prefix and suffix arrays.**
This uses three passes and true O(n). `left[k]` and `right` include
`nums[k]`, so the combine step needed index shifts and boundary conditionals:

~~~python
for k in range(len(nums)):
    ls.append((right[len(nums)-k-1-1] if k < len(nums)-1 else 1)
              * (left[k-1] if k-1 >= 0 else 1))
~~~

**Cleaner form: exclusive prefix, with O(1) extra space.** Store the running value
*before* multiplying it in. Then index `i` already means "strictly left of i", and
the boundary value 1 comes for free. The output array holds the left products,
and a scalar carries the right side:

~~~python
def productExceptSelf(self, nums):
    n = len(nums)
    ans = [1] * n
    left = 1
    for i in range(n):              # ans[i] = product of nums[0..i-1]
        ans[i] = left
        left *= nums[i]
    right = 1
    for i in range(n - 1, -1, -1):  # times product of nums[i+1..n-1]
        ans[i] *= right
        right *= nums[i]
    return ans
~~~

Trace for `[1, 2, 3, 4]`: after pass 1, `ans = [1, 1, 2, 6]`. Pass 2 multiplies
in the right products 24, 12, 4, 1 from the right, which gives `[24, 12, 8, 6]`.
Zeros need no special case because nothing is divided:
`[-1, 1, 0, -3, 3]` → `[0, 0, 9, 0, 0]`.

## Mistakes, in order

| # | What I did | Why it is wrong | Fix |
| --- | --- | --- | --- |
| 1 | Cached the per-index product by value | Not wrong, but O(n) only through the ±30 constraint; with distinct values it is O(n²) | Reuse **partial products** (prefix/suffix), not finished answers |
| 2 | `j += 1` inside `for j in range(...)` | Dead code: `for` reassigns `j` each iteration | Delete it |
| 3 | Inclusive prefix/suffix arrays | Correct, but the off-by-one index math and two conditionals per element are easy to get wrong | Exclusive prefix: store before multiplying |
| 4 | Judged version 2 by its LeetCode runtime ("seems slower") | The percentile is noisy. Here the cache version can really be faster when there are few distinct values (see Evidence) | Judge by Big-O and TLE; investigate only a consistent gap of 2–3× or more |

## Mental model

- **Passes add, nesting multiplies.** 2 or 3 linear passes give O(n). A linear loop
  inside a linear loop gives O(n²). What makes it linear is O(1) work per element,
  which needs a running value carried from the previous step.
- **Exclusive vs inclusive prefix.** "Before including me" (exclusive) removes
  edge cases when the question is "everything except me". Inclusive
  prefixes suit range queries: `sum(l..r) = P[r] - P[l-1]`.
- **The template:** sweep left→right carrying a running value, sweep right→left
  carrying another, combine. It works for any operation you can accumulate step by
  step (product, sum, max, min).

## Next step

LC 42 Trapping Rain Water with the same template: water at `i` =
`min(max left of i, max right of i) - height[i]`. Build prefix max and suffix max,
then try the two-pointer O(1)-space version. Related: LC 303 (range sum, inclusive
prefix), LC 560 (subarray sum = k: prefix sum + hash map), LC 152 (max product
subarray: carry both max and min because of sign flips).

## Evidence

Claude project chat "leetcoding", 2026-12-08. James pasted versions 1 and 2. He
did not report the LeetCode acceptance status; he reported version 2 as "seems
slower". Checked on Linux with Python 3:

- Versions 1, 2 and the exclusive O(1)-space version matched brute force on 5,000
  random arrays (n 2–9, values −3..3, zeros included).
- At n = 10⁵, with values only ±1: cache 0.011 s, version 2 0.019 s, O(1) 0.006 s.
  With about 61 distinct values: cache 0.234 s, version 2 0.028 s, O(1) 0.008 s.
  This shows the D·n factor, and it also shows why the cache version can look
  faster on tests with few distinct values. These are local timings, not
  LeetCode's.

James has not yet typed the exclusive O(1)-space version himself.
