---
type: experience
status: historical
updated: 2026-12-18
problem: 39
difficulty: Medium
pattern: Backtracking (choose / recurse); start index to skip reorderings, reuse allowed
result: solved-with-help
aliases: [LeetCode 39, combination sum, combinationSum, backtracking, start index, unbounded choice, DFS]
---
# LC 39: Combination Sum

Each call means "finish `path` using only `candidates[start:]`". Recursing with
`i` (not `i+1`) allows reuse. Never looking left of `start` turns orderings
into combinations, so `[2,3]` and `[3,2]` are not both produced.

## Problem and pattern

Distinct positive candidates and a target. Return every multiset of candidates
(reuse allowed) that sums to the target.

**Pattern:** backtracking over a choice tree. The state is `(start, path, remain)`.
Requiring non-decreasing index order gives each combination one canonical path
in the tree.

## My approach

~~~python
def combinationSum(self, candidates, target):
    self.res = []
    def go(start, path, remain):
        if remain == 0:
            self.res.append(path)
            return
        if remain < 0:
            return
        for i in range(start, len(candidates)):
            c = candidates[i]
            go(i, path + [c], remain - c)
    go(0, [], target)
    return self.res
~~~

My own words: pick from `candidates[start:]` and never look back. The same
index can be chosen again and again until `remain < 0` cuts the branch.

`path + [c]` builds a **new** list for each call, so appending `path` directly
is safe. Time is about the size of the tree. Depth ≤ target / min(candidates).

## Mistakes, in order

| # | What I did | Why it is wrong | Fix |
| --- | --- | --- | --- |
| 1 | `self.res.append` in the `remain == 0` branch | Without `(...)` it only names the method. Nothing is called, so the result is `[]` with no error | `self.res.append(path)` |

(I came back after a break and rebuilt the idea from the code. The structure was already right.)

## Mental model

~~~
go(0,[],5)                     candidates = [2,3]
├─ 2 → go(0,[2],3)
│      ├─ 2 → go(0,[2,2],1)
│      │      ├─ 2 → -1 ✗
│      │      └─ 3 → -2 ✗
│      └─ 3 → go(1,[2,3],0) ✓
└─ 3 → go(1,[3],2)
       └─ 3 → -1 ✗          ([3,2] is never built: index 0 is left of start=1)
~~~

| Recurse with | Meaning | Problem |
| --- | --- | --- |
| `go(i, ...)` | same item may repeat | 39 |
| `go(i+1, ...)` | each item at most once | 40 (also skip equal neighbours), 78, 216 |
| `go(0, ...)` + used set | order matters | 46 |

## Reshape and transfer

- **Model to avoid:** list every ordering, then remove duplicates afterwards.
- **Reshape:** fix a canonical order (indices never go down), so each answer
  has exactly one path. The `start` argument enforces it.
- **Transfers to:** 40, 77, 78, 90, 216: same skeleton, only the recursion index
  and the duplicate rule change. It is also 17 in backtracking form.

## Next step

1. Mutable `path` version: `path.append(c)`, recurse, `path.pop()`. Then the base
   case must store a **copy** (`path[:]`). Otherwise every stored entry points to
   the same list, which is empty at the end (`[2,3,6,7], 7` → `[[], []]`).
2. Sort first, then `break` once `c > remain`: every later candidate is larger too.
3. Then 40 and 216.

## Evidence

Claude project chat "leetcoding", 2026-12-18. The hint pointed at the
`remain == 0` line, and James fixed it. Python 3: the fixed version matched an
`itertools.combinations_with_replacement` brute force on 3,000 random cases
(1–6 candidates in 2–40, target 1–40), with no duplicate combinations. The
append/pop version without a copy returned only empty lists
(`[2,3,6,7], 7` → `[[], []]`).
