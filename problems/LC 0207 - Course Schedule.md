---
type: experience
status: historical
updated: 2026-12-06
problem: 207
difficulty: Medium
pattern: topological sort (Kahn's algorithm); cycle detection in a directed graph
result: solved-with-help
aliases: [LeetCode 207, course schedule, canFinish, topological sort, Kahn's algorithm, in-degree, cycle detection, prerequisites]
---
# LC 207: Course Schedule

"Keep taking any course whose prerequisites are all done, until you get stuck"
is already the right algorithm. If you get stuck before the end, the leftovers
form a cycle. The speed comes from **when** you re-check a course: re-scanning
everything per pass is slow, and checking a course only when one of its
prerequisites finishes is O(V + E).

## Problem and pattern

`numCourses` courses; each pair `[a, b]` means **b must be taken before a**.
Return whether all courses can be finished. V ≤ 2000, E ≤ 5000.

**Pattern: topological sort.** The courses and pairs form a directed graph
(edge b → a). All courses can be finished exactly when that graph has no cycle.
"Stuck" proves a cycle: every remaining course waits on another remaining course,
and with finitely many courses those waits must loop back.

## My approach

**Accepted version (mine): repeat passes over a dict of remaining prerequisites.**

1. Build once: `pairs[a]` = list of a's prerequisites, with **every** course as a key.
2. Repeat passes: for each course with an empty list that is not yet studied,
   study it and remove it from every other course's list.
3. Stop when a pass adds nothing (or everything is studied). Answer:
   `len(studied) == numCourses`.

~~~python
class Solution(object):
    def canFinish(self, numCourses, prerequisites):
        pairs = {c: [] for c in range(numCourses)}   # every course is a key
        for to_take, needed in prerequisites:
            pairs[to_take].append(needed)
        studied = set()                              # set: O(1) membership
        repeat = True
        while repeat:
            before = len(studied)
            for j in pairs:
                if len(pairs[j]) == 0 and j not in studied:
                    studied.add(j)
                    for k in pairs:                  # "who was waiting on j?" scans all keys
                        if j in pairs[k]:
                            pairs[k].remove(j)
            after = len(studied)
            repeat = before < after and after < numCourses
        return len(studied) == numCourses
~~~

(Shortened from my submission: tuple unpacking in the build loop, `return`
instead of `if/else`; logic unchanged.)

Cost: up to V passes (on the input where course `i` needs `i+1`, only one course
is freed per pass, because the key scan has already gone past the newly freed
course), V keys per pass, and an O(V + E) "who waited on j" scan per studied
course → **O(V·(V+E))**. Fine for V = 2000, too slow for 10⁵.

**Then the O(V+E) version (Kahn's), written by me after hints.** It is the same
idea with two shortcuts:

| part | what it is | why it replaces part of my version |
| --- | --- | --- |
| `need[c]` | count of unfinished prerequisites (in-degree) | I only ever asked "is the list empty?", so a count is enough |
| `unlocks[b]` | courses that have b as a prerequisite | "remove j from everyone's list" really asks "who waits on j?": index by j |
| queue | courses whose count is 0 | no passes; a course is pushed the moment its count hits 0 |

Pop a course, count it, decrement `need` for each course in its `unlocks`, and
push any that reach 0. Every course and every edge is handled once.

My accepted Kahn's code (index loop shortened to tuple unpacking):

~~~python
class Solution(object):
    def canFinish(self, numCourses, prerequisites):
        need = [0] * numCourses                       # unfinished prereqs per course
        unlock = {c: [] for c in range(numCourses)}   # unlock[b] = courses waiting on b
        for target, needed in prerequisites:
            unlock[needed].append(target)
            need[target] += 1
        ready = [c for c in range(numCourses) if need[c] == 0]
        studied = 0
        while ready:
            course = ready.pop()          # order is irrelevant here, so a list is enough
            studied += 1                  # the one choke point every course passes
            for i in unlock[course]:
                need[i] -= 1
                if need[i] == 0:          # event: fires once per course
                    ready.append(i)
        return studied == numCourses
~~~

My own summary after it passed: `need[c]` is the number of prerequisites still
remaining; `unlock[b]` lists the courses for which b is one of the keys; each
notify counts a waiter down, and when it reaches 0 it joins `ready`; every course
popped from `ready` is certainly studiable, so `studied += 1` belongs at the pop.

Measured on Linux with Python 3 (V = 2000, "i needs i+1" chain):

| version | time |
| --- | --- |
| passes with `studied` as a **list** | 7.57 s (TLE) |
| same with `studied` as a **set** (accepted) | 0.20 s |
| Kahn's (reference) | 0.003 s |
| Kahn's (mine, final) | 0.001 s; 0.058 s at V = 10⁵ |

## Mistakes, in order

| # | What I did | Why it is wrong | Fix |
| --- | --- | --- | --- |
| 1 | Checked `pair[1] == j` to block course j, then one forward and one backward pass | Pair direction reversed: that asks "is j a prerequisite of someone?", so it blocks exactly the courses that should come **first**. Fails Example 1 (n = 2, pair `[1,0]` → False) | Course j is free when every pair with `pair[0] == j` has `pair[1]` studied |
| 2 | Direction fixed, but still exactly two passes | A chain in mixed order needs more passes: n = 4, pairs `[3,1]`, `[0,3]`, `[2,0]` (order 1→3→0→2) leaves 2 unstudied → False, answer True | Repeat until a pass adds nothing |
| 3 | Repeat until no progress, scanning all pairs per course, `studied` a list | **Correct** (matched a reference on 3 000 random cases) but **TLE**: 89 s on a shuffled 2000-course chain. Hundreds of passes, each re-checking courses whose prerequisites had not changed | Only re-check a course when one of its prerequisites finishes |
| 4 | Dict of prerequisite lists, but built **inside** the `while` loop; only `to_take` courses as keys; `append(i)` / `remove(i)` with the stale pair index; `pairs.key()`; unguarded `remove` | Rebuilding re-adds removed prerequisites every pass; courses never listed as `to_take` are never studied (Example 1 fails again); `i` is not the course; `remove` raises `ValueError` when absent | Build once before the loop with every course as a key; use `j`; guard with `if j in pairs[k]` |
| 5 | All of 4 fixed, `studied` still a list | `j not in studied` runs for every studied key on every pass: 2000 passes × 2000 keys × O(V) list scan → 7.57 s, TLE | `studied = set()` → 0.20 s, accepted |
| 6 | Kept a shrinking `to_study` list so the removal scan only covers unstudied courses | Shrinks a loop instead of removing it: still V passes × V keys, plus an O(V) `list.remove`. 0.241 s vs 0.229 s, no gain | Remove the loop level: `unlock[j]` and a queue (Kahn's) |
| 7 | Kahn's: `for i in len(prerequisites)` | `TypeError`: an int is not iterable (same slip as the first LC 208 trie) | `range(len(...))` or unpack the pairs |
| 8 | Rebuilt `ready = [c ... if need[c] == 0]` after every pop; `studied` never incremented | Already-taken courses still have `need == 0`, so they return forever (`1, []` loops); the rebuild is the O(V) poll again; always returns False | Append a course only when its count **hits** 0, right after the decrement |
| 9 | `studied += 1` inside the "count hit 0" branch | Counts only unlocked courses, never the ones free from the start: `2, [1,0]` gives 1 → False | Count at `pop()`, which every course passes exactly once |

## Mental model

- **Stuck = cycle.** Topological sort and cycle detection are the same question.
- **Re-check only on change.** A blocked course can only become free when one of
  its own prerequisites finishes. React to that event instead of re-scanning.
- **Store the direction your hot operation asks about.** The repeated question is
  "j just finished, so whom does that affect?", so index by j (`unlocks[j]`).
- **If you only test emptiness, store a count.** Decrementing is O(1);
  `list.remove` is O(len).
- **Membership inside a loop → set or dict.** `x in list` is O(n).
- **Event, not state.** "Push when the count **hits** 0" fires once per course;
  "collect everyone **at** 0" matches finished courses again.
- **Count at the choke point** every item passes through exactly once (the pop).
- **Remove a loop level, don't shrink it.** Halving an inner loop keeps the
  complexity class.
- Remember it as: *count what you need, list who waits on you, queue the free
  ones; each finish ticks down its waiters.*

## Next step

LC 210 (Course Schedule II) with the same code: append each popped course to an
`order` list, and return `order` if it has every course, else `[]`. Write it
without looking. A `deque` with `popleft()` is only needed when the order of
processing matters (BFS levels, LC 1136); `collections` is standard library.

Related: LC 210 (Course Schedule II: append each popped course to an order list),
LC 1136 (Parallel Courses: count BFS levels), LC 269 (Alien Dictionary: build the
edges from adjacent words first). DFS alternative: three-colour cycle detection
(unvisited / on the current path / done).

## Reuse this lesson

When tasks have "must happen before" constraints and the question is whether an
order exists, or what one is: build the graph, then Kahn's (count + who-waits +
queue). When a loop repeats until nothing changes, ask which event can actually
change a result, and trigger work on that event instead. Section index:
[LeetCode map](../README.md).

## Evidence

Claude project chat "leetcoding", 2026-12-06. James pasted every version; he
reported the final (set) version as accepted on LeetCode, but the submission page
was not seen. Checked on Linux with Python 3:

- Attempt 1 run on Example 1 (False) and a three-link chain; the direction-fixed
  two-pass variant run on n = 4, pairs `[3,1]`, `[0,3]`, `[2,0]` (False, expected True).
- Attempt 3 matched a Kahn's reference on 3 000 random small cases; 89.3 s on a
  shuffled 2000-course chain against 0.0006 s for the reference.
- The corrected dict version matched the reference on 3 000 random cases with
  unique pairs; list vs set vs Kahn's timed on the "i needs i+1" chain at V = 2000.
- Attempt 6 timed on the same chain (0.241 s vs 0.229 s).
- Final Kahn's: matched the reference on 5 000 random cases with unique pairs,
  Example 1 True, the two-course cycle False; 0.001 s at V = 2000 and 0.058 s at
  V = 10⁵ on the chain. Acceptance reported by James.
