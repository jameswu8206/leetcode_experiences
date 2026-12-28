# LeetCode experiences

Practice log for intern-level online assessments (timed, hidden test cases).
The aim is **understanding why a solution works and being able to rebuild it from
scratch**, not exhaustive coverage. Each entry in [`problems/`](problems/) records the
approach, the mistakes in the order they happened, the mental model that fixed
them, and the next step.

General concept pages (recursion, pointers, stack/queue trade-offs) live in the
private [Brain Wiki](https://github.com/jameswu8206/Brain-wiki-james); links to it
from here only resolve for the owner.

## How I approach a problem

My recurring failure mode: **simulate the statement literally, then patch** when
it is slow or wrong (recompute per element, reuse finished answers instead of
partial state, manage positions and boundaries by hand). The fix is to
**reshape the problem into a state that updates step by step** before writing
code, like a recursive filter `x[k+1] = f(x[k], u[k])` instead of recomputing
over the whole history.

1. **Per-element question.** Write `ans[i] = f(what?)` and split it into
   independent parts (left / right, before / after, below / above).
2. **Minimal sufficient state.** Can `state[i+1]` come from `state[i]` and
   `x[i+1]` in O(1)? If not, what extra quantity makes it possible (e.g. min as
   well as max when signs flip)?
3. **Sweep direction from dependencies.** Fill in the order where everything you
   depend on is already final (left→right, right→left, or both).
4. **Special structure → state transition.** Zero → reset; pop → un-extend;
   sign → swap max/min; finished prerequisite → decrement a counter. If I am
   about to store positions to handle later, look for the transition instead.
5. **Complexity budget before code.** Work per element × passes. Passes add;
   nesting multiplies.
6. **Stop-and-reformulate trigger.** A second patch to the same idea, or more
   than about three indices / boundaries to keep consistent by hand, means the
   formulation is wrong, not the code.
7. **Adversarial tests from the structure.** Single element, all negative, zeros
   at the ends, sorted / reverse-sorted, duplicates.

| Problem | Literal model (what I did) | Reshaped state | Transition that absorbed the special case |
| --- | --- | --- | --- |
| [238](problems/LC%200238%20-%20Product%20of%20Array%20Except%20Self.md) | Recompute the product per index, cached by value | Running product from the left and from the right | "Except i" → two sweeps |
| [155](problems/LC%200155%20-%20Min%20Stack.md) | Scan for the min; slice to pop | Min-so-far per stack level | Pop un-extends the state |
| [152](problems/LC%200152%20-%20Maximum%20Product%20Subarray.md) | Store zero positions, negative counts, block halves | Running product per direction + best | Zero → reset; odd negatives → prefix or suffix |
| [739](problems/LC%200739%20-%20Daily%20Temperatures.md) | Scan forward; bound by yesterday's answer | Final answers to the right | Fill right to left, jump over blocks |
| [207](problems/LC%200207%20-%20Course%20Schedule.md) | Repeated passes over all courses | In-degree count + queue | Finished course → decrement dependents |
| [139](problems/LC%200139%20-%20Word%20Break.md) | Sum word lengths; then greedy jump to the first word | Every reachable cut `ok[i]` (sentinel `ok[0]`) | Word = jump from a reachable cut; never commit |
| [647](problems/LC%200647%20-%20Palindromic%20Substrings.md) | Running total over prefixes (House Robber) | Interval `(l, r)` grown from each of 2n−1 centers | Both ends match → +1, move both out; bounds in the loop guard |
| [124](problems/LC%200124%20-%20Binary%20Tree%20Maximum%20Path%20Sum.md) | One return value = best in subtree, parent extends it | Returned arm `gain` + recorded `bend` in a shared max | Missing child / negative arm → gain 0; each path counted at its top node |
| [322](problems/LC%200322%20-%20Coin%20Change.md) | Greedy largest coin, then loop over counts | `dp[a]` for every amount, or BFS rounds over amounts | Last coin → `dp[a-c]+1`; impossible = `inf`; first BFS hit = fewest |
| [437](problems/LC%200437%20-%20Path%20Sum%20III.md) | Collect every path's sum in lists | Running sum + `{sum: count}` of the current root-to-node path | Path = difference of two running sums; leaving a node → undo its mark |
| [543](problems/LC%200543%20-%20Diameter%20of%20Binary%20Tree.md) | Pass depth `cur` down, loop with `while` inside the helper | Height returned up; shared `best` | Bend = `l + r` recorded; return `1 + max(l, r)`; `None` → 0 |
| [438](problems/LC%200438%20-%20Find%20All%20Anagrams%20in%20a%20String.md) | Re-sort every window; patch "leaving == entering" | One count table for the window | Every slide = +entering, −leaving (my shortcut was the `+x −x` case) |
| [494](problems/LC%200494%20-%20Target%20Sum.md) | List of every path's sum; buffer reset and swapped per node | `{sum: ways}` per layer, two buffers | Equal sums merge (add `v`, not 1); swap after the whole layer |
| [2](problems/LC%200002%20-%20Add%20Two%20Numbers.md) | Main loop, then one leftover loop per list, then a final carry | `carry`, with a missing digit read as 0 | `total` splits into digit (`% 10`) and carry (`// 10`); leftovers and last carry move into the loop condition |
| [11](problems/LC%200011%20-%20Container%20With%20Most%20Water.md) | Move pointers to "search for a taller bar" (recipe, no proof) | Range `[i, j]` still alive + `best` | Shorter bar has made its best remaining pair → drop it; tie → drop either |
| [17](problems/LC%200017%20-%20Letter%20Combinations%20of%20a%20Phone%20Number.md) | Gather every digit's letters, then combine all at once | List of all partial strings | Each digit extends every partial; base `[""]` = one empty combination |
| [34](problems/LC%200034%20-%20Find%20First%20and%20Last%20Position%20of%20Element%20in%20Sorted%20Array.md) | Find one target, then scan outward; hand-moved `mid` | `[lo, hi)`: left of `lo` is F, from `hi` on is T | "First / last" → first T of `>=` / `>`; last = next fence − 1; missing = insertion point |
| [39](problems/LC%200039%20-%20Combination%20Sum.md) | (risk) list every ordering, then dedupe | `(start, path, remain)` | Indices never go down → one path per combination; `i` = reuse, `i+1` = once |
| [33](problems/LC%200033%20-%20Search%20in%20Rotated%20Sorted%20Array.md) | "Rotation breaks binary search": worried `mid` points the wrong way | Fence of `nums[i] <= nums[-1]` → `k`, then one sorted run | Pivot compared with itself is T → a T always exists; pick the run with the same comparison |
| [32](problems/LC%200032%20-%20Longest%20Valid%20Parentheses.md) | Find each partner, measure the pair, glue blocks with `best_idx` | Stack of blockers only (`-1` + unmatched indices) | Pair → pop (stops blocking, glues neighbours); empty after pop → this `)` is the new wall; length `i - top` |
| [31](problems/LC%200031%20-%20Next%20Permutation.md) | Look for one swap against the last element, fewest swaps | Pivot + descending (maxed-out) suffix | Rightmost that can grow → smallest growth → smallest rest; no pivot (`i = -1`) → the whole array is the suffix |
| [538](problems/LC%200538%20-%20Convert%20BST%20to%20Greater%20Tree.md) | Compare every node with every value seen | `total`, visiting right → node → left | Visiting order makes "all larger values" already summed |
| [23](problems/LC%200023%20-%20Merge%20k%20Sorted%20Lists.md) | Fill a node with the smallest value; expect used-up lists to vanish | Output tail + one current head per list; k lists = balanced rounds of merge-2 | Used-up list = `None`, skipped; leftover → one link; tie → either side (`<=`) |
| [560](problems/LC%200560%20-%20Subarray%20Sum%20Equals%20K.md) | Pick elements recursively (subsets with gaps) | `cur` + `{running sum: times seen}` | Contiguous block = `cur` − front; one lookup covers every start; block from index 0 → empty front `{0: 1}` |
| [19](problems/LC%200019%20-%20Remove%20Nth%20Node%20From%20End%20of%20List.md) | Find the node by value; rebuild the list behind a dummy | Position of `prev`, walked from a dummy attached to `head` | Deleting the head = 0 steps from `dummy` |
| [15](problems/LC%200015%20-%203Sum.md) | Try every value, then check whether the triplet is already there | Sorted row, fixed `a`, live range `[i, j]` to its right | Equal to the previous value → skip; a new `b` forces a new `c` |

After every solved problem, the entry answers three questions: **which model was
wrong or overcomplicated, what reshape made it simple, and where else that
reshape applies.**

## Problem log

| # | Problem | Difficulty | Pattern | Key lesson | Result | Next step |
| --- | --- | --- | --- | --- | --- | --- |
| 2 | [Add Two Numbers](problems/LC%200002%20-%20Add%20Two%20Numbers.md) | Medium | Digit-by-digit addition with carry; linked list build (dummy + tail) | Digit and carry are two halves of **one** `total`: compute it once, then split. Building a list: **attach, then step**; return `dummy.next` | Solved with help: stepped onto a missing node, leftover loop without carry, then a carry check that left out the incoming carry (`[5,5]+[5,4]` → `[0,0]`); O(m+n) / O(m+n) | One-loop version; LC 67, 415, 21, 445 |
| 5 | [Longest Palindromic Substring](problems/LC%200005%20-%20Longest%20Palindromic%20Substring.md) | Medium | Expand around center; interval state | At exit, mismatch or boundary, both pointers are **one step outside** → `s[left+1:right]`. Name what `left` points to at exit before writing `±1` | Solved with help: `s[left-1:right]` (`"cbbd"` → `"cbb"`), `left > 0` skipped index 0, copied loop drifted; `"babad"` passed by luck; O(n²) / O(n) | Keep `(start, length)`; LC 516, 131 |
| 11 | [Container With Most Water](problems/LC%200011%20-%20Container%20With%20Most%20Water.md) | Medium | Two pointers from both ends (elimination) | Keeping the **shorter** bar caps the height while the width shrinks, so its best remaining pair is the current one: drop it. Each move deletes a group of pairs, O(n²) → O(n) | Solved with help: recipe from a short video, then the why (first version did not say which bar stays); O(n) / O(1). Review 2026-12-26: solved with no hints | LC 167 without looking; 15, 42 |
| 15 | [3Sum](problems/LC%200015%20-%203Sum.md) | Medium | Sort + fix one + converging two pointers; skip equal neighbours | Fix `a`, then 2Sum for `-a` to its right. One order `a <= b <= c`, so duplicates are **skipped, not checked**: outer `if` (same `a`), inner `while` (same `b`) | Solved with help: `remove` returns `None`, `[[a]]*k` aliasing, no `i > 0` (`[0,0,0]` → `[]`), `if` instead of `while`, pointer moved before comparing; O(n²) / O(n) | Rewrite without the slice; LC 167, 16, 18 |
| 17 | [Letter Combinations of a Phone Number](problems/LC%200017%20-%20Letter%20Combinations%20of%20a%20Phone%20Number.md) | Medium | Cartesian product, layer by layer | Fold in one digit at a time: new layer = every partial × every letter. Start from `[""]`, not `[]`: layer sizes multiply, so the base must be 1 | Solved with help: stuck combining all lists at once, then `ls = []` returned `[]`; O(n·4ⁿ). Review 2026-12-24: solved with no hints | Backtracking version; LC 78, 46, 22 |
| 19 | [Remove Nth Node From End of List](problems/LC%200019%20-%20Remove%20Nth%20Node%20From%20End%20of%20List.md) | Medium | Linked list edit in place (dummy before head, stop on `prev`) | Stand on the node **before** the target. Steps = target − start: `L-n-1` from `head`, `L-n` from `dummy`. `ListNode(0, head)` attaches; it does not start a copy | Solved with help: matched by value (duplicates), head never deletable, off by one twice (start moved, count kept), unattached dummy → `None`; two passes, O(L) / O(1) | One-pass fixed-gap `fast`/`slow`; LC 876, 203, 24 |
| 20 | [Valid Parentheses](problems/LC%200020%20-%20Valid%20Parentheses.md) | Easy | Stack of open brackets | Top = the only bracket the next closer may match. Test three failures: wrong match, nothing to match, leftovers | Solved with help: `i == "["` (index vs char), `}` matched with `}`, pop on empty, leftovers ignored; O(n) / O(n) | `pair` dict version from blank; LC 1249 |
| 21 | [Merge Two Sorted Lists](problems/LC%200021%20-%20Merge%20Two%20Sorted%20Lists.md) | Easy | Merge two sorted sources (dummy + tail) | Compare heads, **link, then advance**, attach the rest with one link. In a tie, move `list1` on before linking `list2`, or its rest is lost | Solved in one shot, right after LC 23; O(m+n) / O(1) | Two-branch form with `<=` after a gap; LC 876, 148 in node form |
| 23 | [Merge k Sorted Lists](problems/LC%200023%20-%20Merge%20k%20Sorted%20Lists.md) | Hard | K-way merge; balanced pairwise merge (dummy + tail) | "Merge k" = "merge 2" + a good order. **Link, then advance**, every time; `lists[i]` is already a head; a used-up list is `None` but keeps its slot | Solved with help: `node.val =` instead of linking, `lists[i][0]`, advance without link, tie branch linked twice (`[1]+[1]` → `[1]`), `return lists`; scan O(N·k), then pairs O(N log k) (3.96 s → 0.008 s at k = 10⁴) | `mergeTwo` from blank (LC 21); heap version; 148 in node form |
| 31 | [Next Permutation](problems/LC%200031%20-%20Next%20Permutation.md) | Medium | Next permutation (pivot + suffix) | Minimize the **increase**, not the swaps. Descending suffix = maxed out: pivot = first `nums[i] < nums[i+1]` from the right, swap with the first strictly larger value from the right, then make the suffix ascending | Solved with help: compared with the last element, alias and rebinding, `nums[k:].sort()` on a copy, `>` instead of `>=` (`[1,5,1]` → `[1,1,5]`); O(n log n) / O(n) | Reverse the suffix in place: O(n) / O(1); LC 556, 1053 |
| 32 | [Longest Valid Parentheses](problems/LC%200032%20-%20Longest%20Valid%20Parentheses.md) | Hard | Stack of unmatched indices (top = nearest wall) | Measure from the **nearest wall**, not the partner: pairs are popped so they stop blocking, glued blocks come for free, `i - top` needs no +1. Sentinel `-1`; pop **then** check empty | Solved with help: partner distance (misses glue), no sentinel, length from the popped `(`, `best_idx` glue patch (`"(())(()()()"` → 4), check-before-pop crash; O(n) / O(n) | DP and two-counter O(1) versions; LC 20, 84, 1249 |
| 33 | [Search in Rotated Sorted Array](problems/LC%200033%20-%20Search%20in%20Rotated%20Sorted%20Array.md) | Medium | Binary search for a boundary | Rotation still has a fence: first T of `nums[i] <= nums[-1]` = index of the min `k`; then a normal search on `[0,k)` or `[k,n)`, picked by the same comparison | Solved with help: `mid` outside the loop, `for` loop, `ok[]` array, `<` (all F when the min is last), `len-k` slices, flipped run, slice copy + offset, `nums[lo]` past the end; O(log n) | One-pass "sorted half" version; index mapping `nums[i+k-n]`; LC 153, 81, 154 |
| 34 | [Find First and Last Position of Element in Sorted Array](problems/LC%200034%20-%20Find%20First%20and%20Last%20Position%20of%20Element%20in%20Sorted%20Array.md) | Medium | Binary search for a boundary | Search for the **fence**, not the value: first T of `>= target` = left end, first T of `> target` − 1 = right end. T → `hi = mid`, F → `lo = mid + 1`; `hi = len` for "none" | Solved with help: O(n) scan-out, no interval, `<` (wrong shape), `lo = mid` (infinite loop), impossible not-found check; O(log n) | Re-solve at +1 d, +3 d, +1 wk; LC 35, 278, 875 |
| 39 | [Combination Sum](problems/LC%200039%20-%20Combination%20Sum.md) | Medium | Backtracking with start index (reuse allowed) | `go(start, path, remain)`: choose from `candidates[start:]` only, recurse with `i` to reuse. Non-decreasing indices = each combination built once | Solved with help: structure right, but `self.res.append` without `(path)` → `[]`; `path + [c]` copies, so no `path[:]` needed | append/pop + `path[:]`; sort + `break`; LC 40, 216 |
| 124 | [Binary Tree Maximum Path Sum](problems/LC%200124%20-%20Binary%20Tree%20Maximum%20Path%20Sum.md) | Hard | Post-order tree DP; return one arm, record the bend | One value can't do two jobs: **return** `val + max(l, r)` (extendable), **record** `val + l + r` in a shared `best` (final). Clamp arms at 0; every path is counted at its unique top node | Solved with help: single return value (`[1,2,null,3,4]` → 10, correct 9), then a correct 4-branch `None` version; O(n) / O(h) | Clean `gain` form; LC 543, 687, 2246 |
| 128 | [Longest Consecutive Sequence](problems/LC%200128%20-%20Longest%20Consecutive%20Sequence.md) | Medium | Hash set membership; count each run once | Sorting only gives "is `x+1` present?" → set. O(n) by **amortization**: walk each run once, from its start (`x-1 not in s`) or by deleting visited numbers | Solved: expand up/down + remove visited, O(n) amortized (slowness = constants / noise) | Canonical-start version; Union-Find; LC 298 |
| 136 | [Single Number](problems/LC%200136%20-%20Single%20Number.md) | Easy | Pair cancellation; set toggle → XOR | "Exactly twice" → pairs **cancel**: add on first sight, remove on second, the leftover is the answer. XOR = the same toggle per bit in one `int`. A set has no index: `pop()` / `next(iter(s))` | Solved: dict count O(n) space, then set toggle (still O(n) worst case) | XOR version O(1); LC 268, 389, 137, 260 |
| 139 | [Word Break](problems/LC%200139%20-%20Word%20Break.md) | Medium | 1D DP over prefixes; reachability over cuts | `ok[i]` = first `i` letters split; `ok[i]` if some reachable `j` has `s[j:i]` a word. Keep **all** reachable cuts (greedy commits); n letters → **n+1 cuts**, `ok[0] = True` sentinel | Solved with help: length sum, greedy cursor, size-n list (fencepost), then `n+1` DP; O(n²·L) | `maxlen` bound on `j`; LC 140, 91, 322 |
| 141 | [Linked List Cycle](problems/LC%200141%20-%20Linked%20List%20Cycle.md) | Easy | Cycle detection; visited set of nodes | Same loop as 142; the signature asks for a **bool**: `return node is not None`. Easy vs Medium only differs in the O(1) Floyd version (detect vs locate the entry) | Solved (returned the node first); O(n) / O(n) | Floyd phase 1 (slow/fast meet) |
| 142 | [Linked List Cycle II](problems/LC%200142%20-%20Linked%20List%20Cycle%20II.md) | Medium | Cycle detection; visited set of node identities | A cycle = the **same object** again, not the same value. Set of nodes; both stop conditions in the `while`; the first repeat is the entry because nothing points back into the tail | Solved with help: tracked `val` in a list (repeats, O(n²)), then set of nodes; O(n) / O(n) | Floyd + reset to head (`L = kC − x`); LC 287 |
| 146 | [LRU Cache](problems/LC%200146%20-%20LRU%20Cache.md) | Medium | Hash map + recency order | Recency is an order over **all** keys; every `get`/`put` touches (delete + reinsert, since assignment keeps the old position); evict `next(iter(d))`. Size from `len`, not a counter | Solved with help: single `recent` var, no touch on `get`/update, drifting counter, then correct logic failing on LeetCode "Python" 2.7 (unordered dicts) → Python3 | Hash map + doubly linked list; `OrderedDict`; LC 460 |
| 148 | [Sort List](problems/LC%200148%20-%20Sort%20List.md) | Medium | Merge sort; representation boundary | Pick **one representation** per function. Node position = a `ListNode*` you move, not an index; split = slow/fast + cut, merge = relink behind a dummy | Solved with help via nodes → list → nodes (mixed types, leftover by total length, moved `head` before returning); O(n log n) / O(n) | Node form: LC 21, 876, then 148 again; bottom-up O(1) space |
| 152 | [Maximum Product Subarray](problems/LC%200152%20-%20Maximum%20Product%20Subarray.md) | Medium | Prefix / suffix aggregate, reset at 0 | Only zeros and sign matter; an odd-negative block drops one end, so every answer is a **prefix or suffix** of a zero-free block. Two sweeps with a running max, reset after 0 | Solved with help: positives-only reset, then a hand-indexed block version (0/8 tests: value-as-index, missing last element, block/element index mix), then two sweeps; O(n) / O(1) | Max/min-ending-here one pass; LC 53, 918, 1567 |
| 155 | [Min Stack](problems/LC%200155%20-%20Min%20Stack.md) | Medium | Stack with per-level aggregate | LIFO: a pop restores the exact earlier state, so store **min-so-far per level** and never recheck. Slicing copies (O(n)); a set has no order and merges duplicates | Solved with help: slice `pop` + scan `getMin` TLE (26.3 s vs 0.005 s locally), then parallel min stack, O(1) | `<=` space-saving variant; LC 716, 232 |
| 160 | [Intersection of Two Linked Lists](problems/LC%200160%20-%20Intersection%20of%20Two%20Linked%20Lists.md) | Easy | Linked list, shared tail | Compare node **identity** (`is`), not `val`; Python variables are references like `ListNode*` | Solved, O(m+n) memory | O(1) space: length alignment, then the A→B / B→A two-pointer switch |
| 169 | [Majority Element](problems/LC%200169%20-%20Majority%20Element.md) | Easy | Dict counting; Boyer–Moore vote | `max(d)` compares keys: use `max(d, key=d.get)`. Vote: cancel pairs of different values; majority > n/2 cannot run out. Temporary candidates are fine; without the guarantee, verify in a second pass | Solved with help: `max(lib)`, `in lib.keys()` (Py2 list scan); dict O(n)/O(n), vote O(n)/O(1) | LC 229 (> n/3, two candidates) |
| 198 | [House Robber](problems/LC%200198%20-%20House%20Robber.md) | Medium | 1D DP over prefixes; take-or-skip | Don't decide forward; `best[i]` = best over `0..i` = `max(best[i-1], best[i-2]+nums[i])`. Each `best` stands for all plans of its prefix; keep one plan per "what the future can see" | Solved with help: odd/even parity, `best[i-1]` in rob case, preallocate + append; O(n) | Two-variable O(1); LC 213, 337, 740 |
| 200 | [Number of Islands](problems/LC%200200%20-%20Number%20of%20Islands.md) | Medium | Grid flood fill (DFS); connected components | Don't find edges: **count on first touch, then erase the island**. Grid DFS = tree recursion with 4 children; erase before recursing. One-pass labelling fails on a U shape (needs Union-Find) | Solved with help: int/str mixing (31 vs 20 ms), then `int(x) != '1'` always true; O(mn) | Iterative BFS (recursion limit); Union-Find; LC 695, 463, 130, 994 |
| 206 | [Reverse Linked List](problems/LC%200206%20-%20Reverse%20Linked%20List.md) | Easy | Linked list, in-place pointer reversal | The list is only the `.next` arrows: reverse = flip arrows. **Save the old `X.next` before overwriting it**; `cur = head` makes two names for one node, so `cur.next = prev` also changes `head.next` | Solved with help: returned a Python list, then flipped before saving (lost node 2); O(n) / O(1) | Recursive version; LC 92, 24, 25, 234 |
| 207 | [Course Schedule](problems/LC%200207%20-%20Course%20Schedule.md) | Medium | Topological sort (Kahn's); cycle detection | "Take any course whose prerequisites are done until stuck"; stuck = cycle. Re-check a course only when a prerequisite finishes: count + who-waits-on-me + queue is O(V+E) | Solved with help (9 attempts): reversed pair direction, fixed pass count, correct-but-TLE rescans, list membership; then Kahn's after hints (rebuilt ready list, miscounted `studied`); O(V+E) | LC 210 without looking; 1136, 269 |
| 208 | [Implement Trie (Prefix Tree)](problems/LC%200208%20-%20Implement%20Trie%20%28Prefix%20Tree%29.md) | Medium | Trie: dict of children + end flag | A set answers exact match, not prefix. Share prefixes in a tree; walk with a **local cursor** (never move `self.root`); `insert` only ever sets `is_end = True` | Solved with help: list scan (6.96 s vs 0.06 s), moved root, cleared `is_end`, generator in `if`; O(L) per op | `_walk` refactor; LC 211, 648, 1268, 212 |
| 221 | [Maximal Square](problems/LC%200221%20-%20Maximal%20Square.md) | Medium | 2D grid DP, anchored at the cell | dp = biggest square **ending** at this cell, `1 + min(up, left, diag)`; the global best is a separate running max. Brute force was O(N⁵) | Solved with help: L-shape check, TLE brute force, `[[0]*n]*m` aliasing; O(mn) | 1D-row DP; LC 1277, 62, 64, 85 |
| 226 | [Invert Binary Tree](problems/LC%200226%20-%20Invert%20Binary%20Tree.md) | Easy | Tree recursion; base case on `None` | Base case is the **empty tree**, not the leaf; then one-child cases vanish (swapping with `None` is still a swap). Return `root` after mutating | Solved (6 attempts), O(n) / O(h) | Iterative BFS version; LC 104, 100, 101 |
| 236 | [Lowest Common Ancestor of a Binary Tree](problems/LC%200236%20-%20Lowest%20Common%20Ancestor%20of%20a%20Binary%20Tree.md) | Medium | Tree recursion + backtracking; post-order combine | A tree has no index: recurse on children. Paths: append down, pop on a dead end. One-pass: each call reports what its subtree found; first node with reports from both sides is the LCA | Solved two ways: two paths, then one-pass post-order; O(n) / O(h) | BST variant LC 235; post-order template on LC 104, 543 |
| 238 | [Product of Array Except Self](problems/LC%200238%20-%20Product%20of%20Array%20Except%20Self.md) | Medium | Prefix / suffix aggregate | `ans[i]` = left-of-i × right-of-i, each a **running** product (O(1) per step). Passes add, nesting multiplies. Exclusive prefix (store before multiply) removes edge cases | Solved: value cache O(D·n) (O(n) only via ±30), then inclusive prefix/suffix O(n) | Exclusive O(1)-space version; LC 42, 303, 560, 152 |
| 322 | [Coin Change](problems/LC%200322%20-%20Coin%20Change.md) | Medium | 1D DP over amounts (min); BFS with unit edges | Greedy fails (`[1,3,4]`, 6). Last coin: `dp[a] = min(dp[a-c]) + 1`, filled 0..amount. BFS over stairs: round first reached = dp value; snapshot `len(q)` per round, mark seen on enqueue | Solved with help: greedy + buggy merge sort, then memo/table, then BFS (`pop(q[0])`, no level loop); O(amount·n) | Two-list BFS; LC 279, 518 |
| 437 | [Path Sum III](problems/LC%200437%20-%20Path%20Sum%20III.md) | Medium | Prefix sums on a tree path; dict of counts + undo | Path = `cur - earlier`, so look up `cur - target` among **ancestors**. Dict of counts, not a set; base `{0: 1}`; undo with `-= 1` after both children so siblings never see each other | Solved with help: list version O(n·h), then dict version with missing undo, then `del` (erased an ancestor's equal sum); O(n), 30 → 0.6 ms on a 1,000-node chain | LC 560 without looking; LC 113 |
| 438 | [Find All Anagrams in a String](problems/LC%200438%20-%20Find%20All%20Anagrams%20in%20a%20String.md) | Medium | Fixed-size sliding window with a count table | Anagram = equal **counts** (a set drops them). Neighbour windows share l−1 chars: update one table with +entering −leaving; 26-slot compare is O(1) → O(n) | Solved with help: set test, fixed slice end, fencepost, then sorted + shortcut (`break`, `s[-1]` at `i=0`); accepted at O(n·l log l), 58.8 s vs 4.0 ms adversarial | Count-window version; LC 567, 76, 3 |
| 448 | [Find All Numbers Disappeared in an Array](problems/LC%200448%20-%20Find%20All%20Numbers%20Disappeared%20in%20an%20Array.md) | Easy | Hash set membership; index-as-hash | Read the value range first: `[1, n]` fixes the bound (no `largest`) **and** maps value `v` → slot `v-1`, so the array can store "seen" itself (reversible mark) for O(1) extra space | Solved first try: set + derived `largest`; O(n) / O(n) | In-place marking; LC 442, 41, 287 |
| 461 | [Hamming Distance](problems/LC%200461%20-%20Hamming%20Distance.md) | Easy | Bit manipulation; XOR + popcount | "Differ position by position" = XOR; answer = 1-bits of `x ^ y` (`bit_count()`, or Kernighan `n &= n-1`). The `or` loop already pads with 0s, so the length-difference tail was dead code | Solved first try: bit lists + dead length check; O(bits) | LC 477 per-bit counting; 191, 338 |
| 494 | [Target Sum](problems/LC%200494%20-%20Target%20Sum.md) | Medium | Counting DP over states, layer by layer | Paths that reach the same sum merge: `{sum: ways}`, `nxt[k±x] += v`, base `{0: 1}` (one way to choose nothing). **Two buffers**: new `nxt` per layer, swap after the layer | Solved with help: per-node buffer reset (`[1]*5`, 3 → 0, correct 5), then list O(2ⁿ), then dict O(n·S) (122 → 6.8 ms) | Subset-sum reduction P = (target+total)/2; LC 416, 518, 1155 |
| 538 | [Convert BST to Greater Tree](problems/LC%200538%20-%20Convert%20BST%20to%20Greater%20Tree.md) | Medium | BST traversal with a running state | Right → node → left visits largest to smallest, so the answer is a running total. A solution that ignores a given property (BST) is where the speed is hiding | Solved first try, no hints: dict of sums, O(n²), 4.8 s on 10,000 nodes; then O(n) / O(h) with help (tried add/subtract from the root first) | LC 230, 98 without looking; 530 |
| 543 | [Diameter of Binary Tree](problems/LC%200543%20-%20Diameter%20of%20Binary%20Tree.md) | Easy | Post-order tree DP; return one arm, record the bend | Subtree quantities come **up** as return values, not down as a depth. Return `1 + max(l, r)`, record `l + r` (edges) in a shared max, `None` → 0 | Solved with help: passed depth down, infinite `while`, leaf base case, never recorded; then skeleton with blanks; O(n) / O(h) | 110, 687 without looking |
| 560 | [Subarray Sum Equals K](problems/LC%200560%20-%20Subarray%20Sum%20Equals%20K.md) | Medium | Prefix sum + dict of counts | At each position: how many **fronts** can I cut off so exactly `k` remains? Look up `cur - k`, **store `cur`**; base `{0: 1}`; look up before storing. Each block is counted once, at its last index | Solved with help: subset recursion (gaps, infinite), then logged `cur - k` instead of `cur` (`[1,1,1]`, 2 → 1, correct 2); O(n) / O(n) | Blank-page rewrite; LC 974, 525 |
| 647 | [Palindromic Substrings](problems/LC%200647%20-%20Palindromic%20Substrings.md) | Medium | Expand around center; interval state | Palindrome depends on **both ends** → state is `(l, r)`, not a prefix total (`"abc"`/`"bca"` both 3, +1 vs +2). 2n−1 centers, +1 per matching expansion. Guard `while l>=0 and r<len(s) and s[l]==s[r]` | Solved with help: House Robber prefix sum idea, read before bounds check (`IndexError`), shared counter also returned (double count); O(n²) / O(1) | LC 5 same helper; 2D DP version; LC 516, 131 |
| 739 | [Daily Temperatures](problems/LC%200739%20-%20Daily%20Temperatures.md) | Medium | Next greater element; reuse later answers | Reusing yesterday's answer only stops a scan early, so it stays O(n²). Loop right to left so the answers of later days are final, then **jump** `j += ans[j]` over whole blocks | Solved with help (5 attempts): right-to-left jumps, O(n) | Monotonic stack (left to right); LC 496, 503, 901 |

## Patterns seen so far

| Pattern | Problems | Concept to read |
| --- | --- | --- |
| Linked list traversal / shared tail; in-place reversal (prev / cur / saved next) | 160, 206; next: 92, 24, 25, 234 | [Linked-list traversal](https://github.com/jameswu8206/Brain-wiki-james/blob/main/Concepts/Scientific%20Computing%20and%20Software/C%20Algorithm%20Patterns%20and%20Data%20Structures.md#linked-list-traversal-and-reversal); [pointers and what `p->next` means](https://github.com/jameswu8206/Brain-wiki-james/blob/main/Concepts/Scientific%20Computing%20and%20Software/C%20Pointers%2C%20Arrays%2C%20Strings%2C%20and%20Lifetime.md#arrays-and-pointers) |
| Linked list edit in place: dummy attached before `head`, stop on `prev`, rewire once | 19 (count, then walk); next: 19 in one pass, 203, 24, 82, 92 | none yet; edit-vs-build dummy table in [LC 19](problems/LC%200019%20-%20Remove%20Nth%20Node%20From%20End%20of%20List.md#mental-model) |
| Digit-by-digit addition: carry as running state, missing digit = 0; output built with dummy + tail | 2 (three-loop version); next: one-loop 2, 67, 415, 43, 445 | none yet; reading-vs-building table in [LC 2](problems/LC%200002%20-%20Add%20Two%20Numbers.md#mental-model) |
| Merge sort on a linked list: slow/fast split + cut, merge by relinking (dummy + tail) | 148 (list version only), 23 and 21 (merge in node form); next: 876, 148 in node form, 234, 143 | none yet; list→node translation table in [LC 148](problems/LC%200148%20-%20Sort%20List.md#mental-model) |
| K-way merge: smallest of k current heads; balanced pairwise merge, or a min-heap with one entry per source | 23 (scan, pairwise); next: 23 with a heap, 378, 373 | none yet; pointer table in [LC 23](problems/LC%200023%20-%20Merge%20k%20Sorted%20Lists.md#mental-model) |
| Cycle detection: visited set of node identities; Floyd slow/fast (+ reset to head for the entry) | 141, 142 (set versions); next: Floyd for both, 287, 202 | none yet; entry argument and `L = kC − x` in [LC 142](problems/LC%200142%20-%20Linked%20List%20Cycle%20II.md#next-step) |
| Hash map + recency order (ordered dict, or map → doubly-linked-list node): touch on every access, evict the front | 146; next: linked-list version, 460, 432 | none yet; `next(iter(d))` and touch rule in [LC 146](problems/LC%200146%20-%20LRU%20Cache.md#my-approach) |
| Tree recursion / backtracking to a target | 236 | [Recursion and the call stack](https://github.com/jameswu8206/Brain-wiki-james/blob/main/Concepts/Scientific%20Computing%20and%20Software/C%20Algorithm%20Patterns%20and%20Data%20Structures.md#recursion-and-euclidean-gcd); depth-first call tree in [merge sort](https://github.com/jameswu8206/Brain-wiki-james/blob/main/Concepts/Scientific%20Computing%20and%20Software/C%20Algorithm%20Patterns%20and%20Data%20Structures.md#merge-sort-recursive-windows-and-the-three-pointer-merge) |
| Post-order: recurse into children, combine at the parent; tree DP "return one arm, record the bend" | 236 (method 2), 226 (swap, order-free), 124 (gain/bend), 543 (arm/bend, value 1); next: 104, 110, 100, 101, 687 | [Recursion and the call stack](https://github.com/jameswu8206/Brain-wiki-james/blob/main/Concepts/Scientific%20Computing%20and%20Software/C%20Algorithm%20Patterns%20and%20Data%20Structures.md#recursion-and-euclidean-gcd); worked comparison in [LC 236, method 2](problems/LC%200236%20-%20Lowest%20Common%20Ancestor%20of%20a%20Binary%20Tree.md#method-2-one-pass-post-order-recursion) |
| Prefix sum + dict of counts (Two Sum on running sums); on a tree, enter / recurse / undo | 437, 560 (array, no undo); next: 974, 525, 113, 46, 78 | none yet; front/remaining picture in [LC 560](problems/LC%200560%20-%20Subarray%20Sum%20Equals%20K.md#mental-model); sign-in-sheet model and the two undo counterexamples in [LC 437](problems/LC%200437%20-%20Path%20Sum%20III.md#mental-model) |
| Shared prefix / shared tail of two sequences | 160, 236 | none yet (160 compares tails backward, 236 compares path heads forward) |
| Next greater element: monotonic stack / jumping over final answers | 739; next: 496, 503, 901, 84, 42 | none yet; worked trace and the right-to-left jump in [LC 739](problems/LC%200739%20-%20Daily%20Temperatures.md#my-approach). Container background: [stack and queue trade-offs](https://github.com/jameswu8206/Brain-wiki-james/blob/main/Concepts/Scientific%20Computing%20and%20Software/C%20Algorithm%20Patterns%20and%20Data%20Structures.md#stack-and-queue-trade-offs) |
| Stack of unmatched indices: matched pairs popped, top = nearest wall, length `i - top`; sentinel `-1` | 32, 20 (validity only: empty check instead of the sentinel); next: 1249, 84 | none yet; wall picture and the glue trace in [LC 32](problems/LC%200032%20-%20Longest%20Valid%20Parentheses.md#mental-model) |
| 2D grid DP: value anchored at a cell, fill order makes neighbours final | 221; next: 1277, 62, 64, 85 | none yet; coverage picture and "ends here vs best so far" in [LC 221](problems/LC%200221%20-%20Maximal%20Square.md#why-1--minup-left-diag) |
| Grid flood fill / connected components: count on first touch, erase the component | 200; next: 695, 463, 130, 417, 994 | none yet; picture and the U-shape counterexample in [LC 200](problems/LC%200200%20-%20Number%20of%20Islands.md#mistakes-in-order). Recursion shape: [recursion and the call stack](https://github.com/jameswu8206/Brain-wiki-james/blob/main/Concepts/Scientific%20Computing%20and%20Software/C%20Algorithm%20Patterns%20and%20Data%20Structures.md#recursion-and-euclidean-gcd) |
| Trie / prefix tree: dict `char → node` + `is_end` | 208; next: 211, 648, 1268, 212 | none yet; picture and set-vs-trie argument in [LC 208](problems/LC%200208%20-%20Implement%20Trie%20%28Prefix%20Tree%29.md#problem-and-pattern) |
| Topological sort / dependency order (Kahn's: in-degree count + queue) | 207; next: 210, 1136, 269 | none yet; three-part table and timings in [LC 207](problems/LC%200207%20-%20Course%20Schedule.md#my-approach) |
| 1D DP over prefixes: take or skip the current item; state = what the future needs to know | 198, 139 (reachable cuts, sentinel `ok[0]`), 322 (min over last coin, `inf` sentinel); next: 213, 337, 740, 70, 140, 91, 279, 518 | none yet; optimal-substructure and swap argument in [LC 198](problems/LC%200198%20-%20House%20Robber.md#mental-model); stepping-stone picture in [LC 139](problems/LC%200139%20-%20Word%20Break.md#mental-model) |
| Counting / voting / cancellation: dict frequency; Boyer–Moore (different values cancel); set toggle / XOR (equal pairs cancel) | 169, 136; next: 229, 268, 389, 137, 260 | none yet; pairing proof and the > n/2 requirement in [LC 169](problems/LC%200169%20-%20Majority%20Element.md#mental-model) |
| Hash set membership; count each group once (canonical start `x-1 not in s`, or delete on visit); index-as-hash when values are in `[1, n]` (slot `v-1` holds the mark) | 128, 448; next: canonical-start 128, 298, Union-Find 128, in-place 448, 442, 41 | none yet; consume vs canonical-start table in [LC 128](problems/LC%200128%20-%20Longest%20Consecutive%20Sequence.md#mental-model) |
| BFS with unit-cost edges: fewest moves = level of first hit; level snapshot, mark seen on enqueue | 322 (amounts as stairs); next: 279, 752, 127 | none yet; variable-by-variable trace and pull-vs-push table in [LC 322](problems/LC%200322%20-%20Coin%20Change.md#mental-model) |
| Counting DP over states, layer by layer: `{state: ways}`, add `ways` per choice, swap buffers after each layer; base = 1 way to do nothing | 494; next: 494 as subset-sum, 416, 518, 1155, 688 | none yet; template and list-vs-dict trace in [LC 494](problems/LC%200494%20-%20Target%20Sum.md#mental-model) |
| Bit manipulation: int as a bit array; XOR = per-bit `!=` / cancellation, popcount, `n & (n-1)` clears the lowest 1 | 461, 136 (XOR next step); next: 191, 338, 477, 190 | none yet; XOR picture and Kernighan argument in [LC 461](problems/LC%200461%20-%20Hamming%20Distance.md#mental-model) |
| Sliding window: fixed size (count table, +right −left) / variable size (expand right, shrink left) | 438 (sorted version so far); next: 438 count window, 567, 76, 3 | none yet; slide trace and shortcut-as-special-case in [LC 438](problems/LC%200438%20-%20Find%20All%20Anagrams%20in%20a%20String.md#mental-model) |
| Converging two pointers: start at both ends, each move deletes every pair of the dropped element; with sort + skip equal neighbours for distinct results | 11, 15; next: 167, 16, 18, 42 | none yet; elimination argument and tie case in [LC 11](problems/LC%200011%20-%20Container%20With%20Most%20Water.md#mental-model); move table in [LC 15](problems/LC%200015%20-%203Sum.md#mental-model) |
| Next permutation: rightmost pivot, smallest increase, minimal suffix | 31; next: 556, 1053, 47 | none yet; suffix picture and invariant in [LC 31](problems/LC%200031%20-%20Next%20Permutation.md#mental-model) |
| BST order: visit nodes in sorted order, carry a running state | 538 (reverse in-order); next: 230, 98, 530 | none yet; order picture in [LC 538](problems/LC%200538%20-%20Convert%20BST%20to%20Greater%20Tree.md#mental-model) |
| Generate all combinations: layer by layer from one empty partial; backtracking (choose / recurse / undo) | 17 (layer version), 39 (start index, reuse); next: backtracking 17, 40, 216, 78, 46, 22 | none yet; layer-size picture and base-case argument in [LC 17](problems/LC%200017%20-%20Letter%20Combinations%20of%20a%20Phone%20Number.md#mental-model) |
| Binary search for a boundary: yes/no question shaped `F…F T…T`, find the first T; on an array or on the answer | 34, 33 (rotation fence `<= nums[-1]`, then search one run); next: 153, 81, 154, 35, 278, 704, 875, 1011 | none yet; fence picture and the two questions in [LC 34](problems/LC%200034%20-%20Find%20First%20and%20Last%20Position%20of%20Element%20in%20Sorted%20Array.md#mental-model) |
| Palindromes: expand around center (2n−1 centers); interval DP `dp[l][r]` from `dp[l+1][r-1]` | 647, 5; next: 516, 131 | none yet; prefix-count counterexample and short-circuit guard in [LC 647](problems/LC%200647%20-%20Palindromic%20Substrings.md#mistakes-in-order); loop exit state in [LC 5](problems/LC%200005%20-%20Longest%20Palindromic%20Substring.md#mental-model) |
| Prefix / suffix aggregate: "everything except i" = exclusive prefix × exclusive suffix (running value from each side) | 238, 152 (reset at 0); next: 42, 303, 560 | none yet; template and exclusive-vs-inclusive in [LC 238](problems/LC%200238%20-%20Product%20of%20Array%20Except%20Self.md#mental-model) |
| Stack with per-level aggregate (parallel min/max stack): LIFO keeps buried summaries valid | 155; next: 716, 232 | none yet; trace and LIFO argument in [LC 155](problems/LC%200155%20-%20Min%20Stack.md#mental-model); container costs in [stack and queue trade-offs](https://github.com/jameswu8206/Brain-wiki-james/blob/main/Concepts/Scientific%20Computing%20and%20Software/C%20Algorithm%20Patterns%20and%20Data%20Structures.md#stack-and-queue-trade-offs) |

## Recurring mistakes to check before submitting

Collected across entries; add a line when a mistake shows up a second time.

- **Identity vs value:** on node problems, `a is b` (same object) is usually what
  the problem means; `a.val == b.val` is a different question. (160; 236 used
  `==`, which only works because `TreeNode` has no `__eq__`; 739 did the
  reverse: `x is not 0` on numbers, where `!=` is correct;
  200: `int(x) != '1'` compares int with str and is always `True`, silently.
  Keep one type per container; 142: stored `node.val` in "seen", so repeated
  values looked like a cycle — store the nodes;
  19: deleted every node whose `val` matched, so duplicates went too)
- **Loop stops one early:** `while node.next is not None` skips the last node;
  use `while node is not None` when every node must be visited. (160;
  5: `while left > 0` never compared index 0; use `left >= 0`)
- **Python negative index:** `arr[-1]` is the last element, not an error. Check
  the index bound *before* indexing. (160; 198 avoided it: `best[i-2]` at
  `i = 1` would read `best[-1]`, so `best[1]` is set explicitly;
  438: `s[i-1]` at `i = 0` read the last char and fired a fake shortcut;
  647: compared `s[l] == s[r]` before the bounds check → `IndexError`. Put the
  bounds first in one `while` guard and let `and` short-circuit;
  34: `nums[left] == target and left >= 0` read `nums[-1]`;
  15: `nums[i] == nums[i-1]` at `i = 0` skipped the first element of `[0,0,0]`)
- **`for i in len(x)`:** `len` returns an int, which is not iterable; use
  `range(len(x))` or iterate the items directly. (208, 207)
- **Treating a linked structure like an array:** list and tree nodes have no
  index (`root[0]`, `for i in root` fail). Move by following `.next` /
  `.left` / `.right`; for a whole tree, recurse. (160: walk, no `p+1`; 236;
  206: reordering a Python list of nodes does not change their `.next`;
  148: `len`/slicing on a `ListNode`, and two helpers on different types;
  23: `lists[i][0]`, but `lists[i]` is already the head)
- **One call sees one level; recursion sees all:** if a helper only checks
  `node.left`/`node.right`, it must call itself on them. Each call appends only
  its own node. (236, **twice**: `find_path`, then `node.left is p` in method 2)
- **Missing or partial base case / fall-through:** start every tree recursion
  with `if node is None: return ...`; make every branch return, because Python
  silently returns `None` at the end of a function. (236 method 2; 226: leaf
  as base case crashed on one-child nodes and `[]`, and `return root` was missing;
  200 got it right: call on all 4 neighbours and let the base case filter;
  543: leaf base case again, crashed on one-child nodes)
- **Passing down what should come up:** a value about the subtree (height,
  bend, count) is a **return value**; an argument passed down only knows the
  path from the root. One call = one node: no `while` over `node` inside a
  recursive helper. (543; 124 had the same arm/bend split)
- **Calling a method by its bare name:** inside a class, `invertTree(...)`
  is a `NameError`; use `self.invertTree(...)` or a nested helper, and keep
  the call matching the helper's parameters. (236, 226)
- **Naming swapped dimensions:** `row = len(matrix[0])` is the width. Name
  by meaning (`m` rows, `n` cols) and index `matrix[row][col]`. (221)
- **Moving the handle you return:** walk with a separate cursor; `head`,
  `self.root` or `dummy` must stay put. (208: moved `self.root`; 148: advanced
  `head` during write-back, returned `None`; 2: returned the build cursor
  instead of `dummy.next`)
- **Link, then advance:** when building a list, `node.next = x` and `node = node.next`
  are one move. Advancing without linking lands on `None`; linking twice without
  advancing drops a node. (2: stepped onto a missing node; 23, **twice**: no link at
  all, then the tie branch)
- **Two names, one object:** `cur = head` copies a reference; writing
  `cur.next` also changes `head.next`. Read/save any field before overwriting it
  through another name. (206: lost the rest of the list; 221: see below;
  31: `nxt = nums` made `nxt == nums` always true)
- **Changing a copy or a local name instead of the input:** `nums[k:].sort()` sorts
  a temporary copy and `nums = sorted(nums)` only rebinds the name. For in-place
  problems use `nums[k:] = ...`, `nums.sort()` or swaps. (31, **twice**)
- **List-of-lists aliasing:** `[[0]*n]*m` is m references to one row; use
  `[[0]*n for _ in range(m)]`. Can pass the examples and still be wrong. (221;
  15: `[[a]]*k` then `+=` put every pair into one shared list)
- **Correct but TLE means the idea is the problem:** before adding branches or
  micro-fixes, count the worst-case work (passes × items × cost per check) and
  find the input that maximizes it. (739: bounded rescans; 207: repeated passes,
  89 s, then `in` on a list inside the pass loop, 7.6 s; 155: list slicing in
  `pop` copies the list, plus an O(n) `getMin` scan; 33: slicing a run before a
  binary search copies O(n) and shifts the indices — pass `lo, hi` instead)
- **Modifying a `for` loop variable:** `j += 1` (or `j += ans[j]`) inside
  `for j in range(...)` is overwritten on the next iteration; use `while` if you
  need to move the index yourself. (739: lost the jump; 238: dead `j += 1`)
- **Index vs value:** `for i in nums` gives values; storing that as an index
  (`start = i`) silently builds a wrong `range`, and negative values wrap around.
  Use `enumerate` or `range(len(...))` when you need positions. (152;
  322: `q.pop(q[0])` popped at index = stair value → IndexError on `[5]`, 20;
  problem 20: `i == "["` instead of `s[i]`, silently always `False`)
- **Initial best of 0:** if the answer can be negative, start from `nums[0]`
  (or `-inf`), not 0. (152)
- **Fencepost / missing empty state:** n items have n+1 boundaries; a DP over
  prefixes needs a slot for the empty prefix. Size `n+1` with a sentinel
  (`ok[0] = True`) instead of special-casing the first step, like a dummy head
  node. (139: size-n `ok` returned the answer for `s` minus its last letter;
  148: dummy head in merge; 124: `None` for a missing child forced 4 branches,
  gain `0` removes them; 322: `inf` for impossible so `inf + 1` stays out of `min`;
  17: `ls = []` has nothing to extend, so every layer stays empty; `[""]` is the
  one empty combination; 34: binary search with `hi = len` so "no T" has its own slot;
  33: `nums[i] < nums[-1]` was F at the pivot itself, so "min is last" had no T →
  `<=` makes a T certain; 32: no `-1` sentinel → first `)` popped an empty stack;
  19: `L-n` steps from `head` overshot `prev`, then `L-n-1` from `dummy` fell one
  short: steps = target − start, so recount when the start moves.
  Habit: plug the fixed element / first step into the rule before coding)
- **Committing to one choice (greedy) when a later step may need another:**
  keep every reachable state instead. (198: odd/even parity; 139: jump to the
  first word found; 322: largest coin first, `[1,3,4]`, 6 → 3 instead of 2)
- **Return type:** return what the signature asks for (a node, an index, a list),
  not a printed value or a Python list of nodes. (160, 206; 141: returned the
  node where a `bool` was asked — reread the signature when reusing a loop;
  23: returned `lists` instead of `lists[0]`)
- **LeetCode "Python" is 2.7:** the `class X(object)` template means Python 2.
  Dicts are unordered there and `d.keys()` is a list scan. Pick **Python3**.
  (169: `in lib.keys()`; 146: correct LRU logic failed because dict order is by
  hash slot)
- **Hand-kept counter next to a container / second source of truth:** a
  second copy of a quantity drifts (e.g. `+= 1` on an update that added
  nothing). Use `len(container)`. (146; 647: counted in shared
  `self.accumulated` **and** added the returned running total → double count.
  A helper returns its result *or* mutates shared state, not both;
  2: the digit and the carry check each wrote out the sum, and only one included
  the incoming carry. Name it `total` once)
- **"Exists?" instead of "how many?":** `in`, a set, and `if ...: += 1` collapse
  duplicates. If the problem counts, store counts. (438: set dropped letter
  counts; 437: `in vals`, then a set of running sums)
- **Per-layer work inside the per-node loop:** in a level-by-level BFS / DP,
  creating the next buffer, swapping it in and counting the step happen **once
  per layer**, outside the loop over the layer's nodes. (322: `step += 1` per
  dequeued stair → 3 instead of 2; 494: `tmp = []` and `final = tmp` per node →
  only the last node's children survived, `[1]*5`, 3 → 0 instead of 5)

## How to add an entry

1. Copy [TEMPLATE.md](TEMPLATE.md) into `problems/LC <4-digit number> - <Title>.md`.
2. Fill it in briefly: problem and pattern, my approach, mistakes in order (with
   why), mental model, reshape and transfer, next step, evidence.
3. Add one row to **Problem log** above. If the pattern is new, add a row to
   **Patterns seen so far**; if no concept page exists yet, leave the cell as
   "none yet" rather than writing a concept inside the log. If the reshape is a
   clear example, add a row to the table in **How I approach a problem**.
4. If a mistake repeats an earlier one, add it to **Recurring mistakes**.
5. Run `python3 tools/check_links.py` and add a one-line entry to
   [CHANGELOG.md](CHANGELOG.md).
