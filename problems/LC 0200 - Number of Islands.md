---
type: experience
status: historical
updated: 2026-12-07
problem: 200
difficulty: Medium
pattern: grid flood fill (DFS), connected components
result: solved-with-help
aliases: [LeetCode 200, number of islands, numIslands, flood fill, sink, connected components on a grid, union-find islands]
---
# LC 200: Number of Islands

Don't look for an island's edges. **Count an island the first time you touch it,
then erase the whole island** so it can never be counted again. The erase spreads
until it runs out of connected land, so the boundary is found as a side effect.
The erase is tree recursion with **4 children** instead of 2.

## Problem and pattern

Grid of `'1'` (land) and `'0'` (water), as **strings**. Count groups of land
connected up/down/left/right.

**Pattern:** connected components on a grid. Each land cell is a graph node with
up to 4 neighbours; flood fill (DFS/BFS) claims one whole component per start.

~~~text
1 1 0 0     scan hits (0,0): count = 1, erase its island
1 0 0 1     scan hits (1,3): count = 2, erase its island
0 0 1 1     every other '1' is already erased, so it is skipped
~~~

## My approach

~~~python
def numIslands(grid):
    m, n = len(grid), len(grid[0])

    def sink(r, c):
        # base case: off the grid, or not unvisited land (bounds BEFORE indexing)
        if r < 0 or r >= m or c < 0 or c >= n or grid[r][c] != '1':
            return
        grid[r][c] = '0'          # erase BEFORE spreading, or two neighbours ping-pong forever
        sink(r + 1, c)
        sink(r - 1, c)
        sink(r, c + 1)
        sink(r, c - 1)

    count = 0
    for r in range(m):
        for c in range(n):
            if grid[r][c] == '1':
                count += 1
                sink(r, c)
    return count
~~~

Time **O(mn)**: each cell is touched by the scan once and by at most 4 neighbour
calls. That is optimal, since every cell must be read. Space O(mn) worst case for
the recursion stack. The base case rejects bad calls ("call on all 4, let the
base case filter"), the same lesson as the empty-tree base case in
[LC 226](LC%200226%20-%20Invert%20Binary%20Tree.md).

## Mistakes, in order

| # | What I did | Why it is wrong | Fix |
| --- | --- | --- | --- |
| 1 | Idea: find each island's edges and count when all 4 sides are closed | Answers a harder question than asked; the code gets messy fast | Reframe: count on first touch, then erase the island (flood fill) |
| 2 | Idea: one pass, new label if no marked neighbour, else copy a neighbour's label | When a cell is scanned, only **up and left** are already labelled. A U shape `[101,111]` gets two labels (count 2) and they only meet later at the bottom-right cell. | Flood fill looks ahead. To rescue the labelling idea: merge labels with **Union-Find** and `count -= 1` per merge |
| 3 | Correct, but `int(grid[r][c]) == 0` checks and `grid[r][c] = 0` (int written into a str grid) | Worked only because `int()` accepts both `'0'` and `0`; mixed types are fragile, and the extra calls were 31 ms vs 20 ms on 300×300 | Keep strings: `grid[r][c] != '1'`, write `'0'` |
| 4 | Switched to strings but kept `int(grid[r][c]) != '1'` | `1 != '1'` is always `True` in Python (int never equals str, and no error is raised). `sink` returned immediately, so every land cell counted as its own island: example 1 gave 9 instead of 1. | Drop `int(...)` |

## Mental model

- **Count on first touch + erase.** Erasing doubles as the visited set, so no
  extra array is needed. Erase before recursing, or the 1×2 grid `1 1` recurses
  (0,0) → (0,1) → (0,0) forever.
- **Grid DFS = tree recursion with 4 children.** Base case first, then do the work,
  then recurse.
- **Python compares mismatched types silently.** `==` / `!=` across int and str
  just says "not equal". After changing a representation, check every place that
  reads it.

## Next step

- **Iterative BFS/DFS (do this before an OA).** Python's default recursion limit
  is 1000; at that limit a 300×300 all-land grid raised `RecursionError` (run on
  Linux). LeetCode accepted the recursive version, so its limit is evidently higher;
  an OA platform may not be. Hint: keep your own container (`deque` + `popleft` =
  BFS, list + `pop` = DFS). **Erase when you push, not when you pop**. Why? A cell
  seen by two neighbours before it is popped.
- **Union-Find version** of mistake 2's labelling idea; it is the standard method
  for LC 305 (islands added over time).
- Same flood-fill template: LC 695 (max area), 463 (perimeter), 130 (surrounded
  regions), 417 (Pacific Atlantic), 994 (rotting oranges, multi-source BFS).

## Evidence

Claude project chat "leetcoding", 2026-12-07. Attempts 3 and 4 and the final code
are from the chat; ideas 1 and 2 were discussed, not coded. Final code and
attempt 4 re-run in Python 3 on LeetCode examples 1 and 2, the 1×2 grid `1 1` and the
U shape: final returned 1, 3, 1, 1; attempt 4 returned 9, 7, 2, 5. Timing (mean
of 5 on a random 300×300 grid): `int()` version 31 ms vs string version 20 ms,
same count. The recursion-limit result was measured at the default limit 1000.
LeetCode acceptance of attempt 3 is inferred from James's report that it ran
("quite slow"); the final submission result was not seen.
