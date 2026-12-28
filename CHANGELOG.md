# Changes

## 2026-12-28 — LC 5 longest palindromic substring

Added the **LC 5** log: same `expand` helper as 647, three mistakes (`left-1` instead of `left+1`, `left > 0`, duplicated loop), loop exit state as the mental model. README: log row, 5 added to the palindrome pattern row and to the loop-stops-early mistake. Checked with Python 3 against brute force on 20,000 random strings.

## 2026-12-26 — LC 11 review

Updated the **LC 11** log: re-solved with no hints, same algorithm; the proof was not restated. README: result cell. Checked with Python 3 against brute force on 20,000 random arrays.

## 2026-12-25 — LC 15 3Sum

Added the **LC 15** log: sort, fix one number, two pointers on the rest; six mistakes in order (`remove` returns `None`, number reuse, shared list, missing `i > 0`, `if` vs `while` skip, move before comparing). README: log row, protocol-table row, 15 added to the converging-two-pointers pattern and to the negative-index and list-aliasing mistakes. Checked with Python 3 against brute force on 138,916 inputs.

## 2026-12-24 — LC 17 review

Updated the **LC 17** log: re-solved with no hints, seeding from the first digit instead of `[""]`; compared the two bases. README: result cell. Checked with Python 3 against `itertools.product` on all 4,680 digit strings of length 1–4.

## 2026-12-24 — LC 19 remove nth node from end of list

Added the **LC 19** log: count, then walk from a dummy to `prev`; six mistakes in order (match by value, tail crash, head never deletable, two off-by-ones, unattached dummy), edit-vs-build dummy table, final version counts without a list (O(1) space), one-pass version left as next step. README: log row, protocol-table row, new edit-in-place pattern row, 19 added to the identity-vs-value and fencepost mistakes. Checked with Python 3 against list deletion on all 6,015 small cases.

## 2026-12-23 — LC 20 valid parentheses

Added the **LC 20** log: index stack carried over from LC 32, four mistakes in order (`i` vs `s[i]`, wrong opener, pop on empty, leftovers), `pair` dict as the same idea with less repetition. README: log row, 20 added to the unmatched-stack pattern row and the index-vs-value mistake. Checked with Python 3 against a brute force on all bracket strings of length 1–7.

## 2026-12-23 — LC 21 merge two sorted lists

Added the **LC 21** log: one-shot solution right after LC 23, why the tie branch must advance `list1` before linking `list2`, two-branch `<=` form as next step. README: log row, 21 added to the merge-sort pattern row. Checked with Python 3 against `sorted()` on 20,000 random pairs.

## 2026-12-23 — LC 560 subarray sum equals k

Added the **LC 560** log: front/remaining picture, odometer analogy, full trace, four mistakes in order (subset recursion, infinite recursion, reset counter, logging `cur - k` instead of `cur`), subarray vs subsequence vs subset table. README: log row, protocol-table row, 560 added to the prefix-sum pattern row. Checked with Python 3 against an all-subarrays brute force on 20,000 random arrays.

## 2026-12-23 — LC 23 merge k sorted lists

Added the **LC 23** log: scan of all heads O(N·k), then balanced pairwise merge O(N log k); eight mistakes in order (value instead of link, `None` slots, `lists[i][0]`, tie branch linked twice, `return lists`); heap version left as next step. README: log row, protocol-table row, new k-way-merge pattern row, 23 added to the merge-sort pattern, new recurring mistake "link, then advance" (2, 23), 23 added to the array-thinking and return-type mistakes. Checked with Python 3 against `sorted()` on 20,000 random inputs.

## 2026-12-21 — LC 538 convert BST to greater tree

Added the **LC 538** log: solved first try with a dict of sums and two walks (O(n²)); then the O(n) reverse in-order version, with the root-first add/subtract attempt recorded. README: log row, protocol-table row, new BST-order pattern row. Checked with Python 3 against a brute force on 5,000 random BSTs.

## 2026-12-21 — LC 31 next permutation

Added the **LC 31** log: pivot + descending suffix, eight mistakes in order (last-element comparison, alias, sorting a copy, `>` vs `>=`), in-place reversal left as next step. README: log row, protocol-table row, new next-permutation pattern row, 31 added to the aliasing mistake, new recurring mistake "changing a copy or a local name". Checked with Python 3 against an all-permutations brute force on 20,000 random arrays.

## 2026-12-19 — LC 32 longest valid parentheses, LC 33 search in rotated sorted array

Added the **LC 33** log: rotation fence (first T of `nums[i] <= nums[-1]`) then a lower-bound search on one run, nine mistakes in order (`<` vs `<=`, `len-k` slices, flipped run, slice copy, insertion point past the end), duplicate case as the limit. Added the **LC 32** log: stack of unmatched indices with sentinel `-1`, measure from the nearest wall, six mistakes in order (partner distance, `best_idx` glue patch, check before pop). README: two log rows, two protocol-table rows, 33 added to the boundary-binary-search pattern, new stack-of-unmatched-indices pattern row, 32/33 added to the fencepost and TLE/copy mistakes. Checked with Python 3: 33 against `list.index` on 50,000 random rotated arrays; 32 against an all-substrings brute force on 20,000 random strings.

## 2026-12-18 — LC 34 first and last position

Added the **LC 34** log: boundary binary search (first T of `>=` / `>`), six mistakes in order, fence picture with the `len` slot, re-solve schedule (+1 d, +3 d, +1 wk). README: log row, protocol-table row, new boundary-binary-search pattern row, 34 added to the negative-index and fencepost mistakes. Checked with Python 3 against a linear scan and `bisect_left` on 50,000 random sorted arrays.

## 2026-12-18 — LC 543 diameter of binary tree

Added the **LC 543** log: arm/bend post-order DP, four mistakes in order (depth passed down, infinite `while`, leaf base case, never recorded), down-vs-up table. README: log row, protocol-table row, 543 added to the post-order pattern row and the base-case mistake, new recurring mistake "passing down what should come up". Checked with Python 3 against an all-pairs BFS brute force on 3,000 random trees.

## 2026-12-18 — LC 39 combination sum

Added the **LC 39** log: backtracking with a start index, `i` vs `i+1` vs used-set table, the bare `self.res.append` mistake, and the copy rule (`path + [c]` vs append/pop + `path[:]`) as the next step. README: log row, protocol-table row, 39 added to the generate-all-combinations pattern row. Checked with Python 3 against a `combinations_with_replacement` brute force on 3,000 random cases.

## 2026-12-16 — LC 17 letter combinations

Added the **LC 17** log: layer-by-layer Cartesian product, why the base is `[""]` and not `[]`. README: log row, protocol-table row, new generate-all-combinations pattern row, 17 added to the missing-empty-state mistake. Checked with Python 3 against `itertools.product` on all digit strings of length 1–4.

## 2026-12-16 — LC 11 container with most water

Added the **LC 11** log: two pointers as elimination, why the shorter bar can be dropped, tie case. README: log row, protocol-table row, new converging-two-pointers pattern row. Checked with Python 3 against brute force on 20,000 random arrays.

## 2026-12-16 — LC 2 add two numbers

Added the **LC 2** log: three-loop version with a carry, five mistakes in order (building by stepping onto a missing node, returned cursor, leftover loop without carry, dropped last carry, carry check without the incoming carry), reading-vs-building table, one-loop version left as next step. README: log row, protocol-table row, new digit-addition pattern row, 2 added to two recurring mistakes (moving the returned handle; second source of truth). Checked with Python 3 against integer addition on 20,000 random pairs.

## 2026-12-15 — LC 437 path sum III

Added the **LC 437** log: bottom-up list version O(n·h), then running sum + dict of counts O(n); six mistakes in order, with counterexamples for the missing undo (`[1,2,7]`, 5) and for `del` (`[1,0,5]`, 5). README: log row, protocol-table row, new prefix-sum-with-undo pattern row, new recurring mistake "exists vs how many" (438, 437). Checked with Python 3 against a brute force on 5,000 random trees.

## 2026-12-14 — LC 438 find all anagrams

Added the **LC 438** log: seven mistakes in order (set drops counts, fixed slice end, fencepost, rebuilt set, `break` vs `continue`, `s[-1]` at `i = 0`, patch instead of a count table), slide trace, count-window skeleton as next step. README: log row, protocol-table row, new sliding-window pattern row, 438 added to the negative-index mistake. Checked with Python 3 against a `Counter` brute force on 20,000 cases; timed sorted vs count window.

## 2026-12-14 — LC 448 disappeared numbers

Added the **LC 448** log: set version, unnecessary `largest` (the constraint fixes the bound), index-as-hash picture, in-place marking left as a hint. README: log row; 448 and index-as-hash added to the hash-set pattern row. Checked with Python 3 on 20,000 random arrays.

## 2026-12-14 — LC 494 target sum, LC 461 Hamming distance

Added logs for **LC 494** (per-node buffer reset bug with the `[1]*5`, 3 counterexample, list O(2ⁿ) → `{sum: ways}` dict DP, base case `{0: 1}`, reusable counting-DP template, subset-sum reduction as next step) and **LC 461** (bit lists with a dead length check → XOR + `bit_count`, Brian Kernighan `n & (n-1)`, LC 477 as next step). README: two log rows, protocol-table row for 494, two new pattern rows (counting DP over states; bit manipulation), new recurring mistake "per-layer work inside the per-node loop" (322, 494). Checked with Python 3: 494 list and dict versions against a brute force on 2,000 random cases; 461 four ways on 100,000 random pairs.

## 2026-12-13 — LC 128 longest consecutive, LC 124 max path sum, LC 322 coin change

Added logs for **LC 128** (hash set + consume-on-visit, amortized O(n), consume vs canonical-start table), **LC 124** (return one arm / record the bend, `[1,2,null,3,4]` counterexample, `None` vs neutral `0` gain, every path counted at its top node) and **LC 322** (greedy counterexample, last-coin recurrence, memo vs table vs BFS, pull vs push, BFS `pop(q[0])` and missing level-snapshot bugs). README: three log rows, two protocol-table rows, 124 added to the post-order row, 322 to the 1D-DP row, two new pattern rows (hash-set count-once; unit-edge BFS), recurring-mistake updates (index vs value, greedy commit, neutral sentinel). Checked with Python 3: 128 on 20,000 random arrays, 124 against an all-pairs brute force on 5,000 random trees, 322 BFS against the dp table on 20,000 cases.

## 2026-12-11 — LC 136 single number, LC 647 palindromic substrings

Added logs for **LC 136** (dict count → set toggle, set has no index, XOR as the per-bit toggle left as next step, link to Boyer–Moore cancellation in 169) and **LC 647** (why a prefix running total fails, expand around center, three mistakes: House Robber framing, read before bounds check, shared counter also returned). README: two log rows, protocol-table row for 647, 136 merged into the counting/cancellation pattern row, new palindrome pattern row, 647 added to two recurring mistakes (bounds before indexing; second source of truth). Checked with Python 3 on 20,000 random cases each (647 against an O(n³) brute force).

## 2026-12-10 — LC 139 word break

Added the **LC 139** log: reachable-cut DP with an `ok[0]` sentinel, four mistakes in order (length sum, greedy cursor, size-n fencepost, "closest T" reasoning), stepping-stone picture, length-n variant compared, `maxlen` next step. README: problem-log row, protocol-table row, 139 added to the 1D-DP pattern row, two new recurring mistakes (fencepost / missing empty state; greedy commit). Checked on 50,000 random cases.

## 2026-12-10 — LC 146 LRU cache, LC 142 / 141 linked list cycle

Added logs for **LC 146** (touch-on-every-access with an ordered dict, `next(iter(d))` explained, five mistakes ending in the LeetCode Python 2.7 dict-order failure), **LC 142** (visited set of node identities, why the first repeat is the entry, Floyd as next step) and **LC 141** (same loop, bool return). README: three log rows, two pattern rows (cycle detection; hash map + recency order), recurring-mistake updates (identity vs value, return type) and two new lines (LeetCode "Python" = 2.7; hand-kept counter). Checked with Python 3 on 20,000 random cases each.

## 2026-12-09 — LC 148 sort list

Added the **LC 148** log: accepted nodes → list → nodes merge sort, four mistakes in order (mixed representations, missing base case/returns, leftover chosen by total length, moved `head` before returning), the list→node translation table with the C-pointer view, reshape-and-transfer, and the node-form next steps (LC 21, 876). README: new row, linked-list merge-sort pattern row, array-habit line extended, new recurring mistake "moving the handle you return" (208, 148). Final code matched `sorted()` on 5 000 random lists.

## 2026-12-09 — Repository created from the Brain Wiki LeetCode section

Moved the LeetCode practice log out of the Brain Wiki into its own repo: 14 problem
entries (152, 155, 160, 169, 198, 200, 206, 207, 208, 221, 226, 236, 238, 739),
the problem/pattern/recurring-mistake tables (now the README), and the entry
template. Added the "How I approach a problem" protocol (state reshaping, stop-and-
reformulate trigger) and a "Reshape and transfer" block in the template. Links to
wiki concept pages are now absolute GitHub URLs; a small relative-link checker
replaces the wiki's `tools/check.mjs`. Earlier history is in the wiki's CHANGELOG.
