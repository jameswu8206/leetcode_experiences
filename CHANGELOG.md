# Changes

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
