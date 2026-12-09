---
type: experience
status: historical
updated: 2026-12-08
problem: 155
difficulty: Medium
pattern: stack with per-level aggregate (parallel min stack)
result: solved-with-help
aliases: [LeetCode 155, min stack, MinStack, getMin, auxiliary stack, prefix min on a stack]
---
# LC 155: Min Stack

A stack is **LIFO**, so a pop returns it to **exactly** the state before the
matching push. If each level stores "min of everything up to here", that record
never goes stale. A pop then restores the previous min automatically, with no
recheck needed.

## Problem and pattern

Design a stack with `push`, `pop`, `top` and `getMin`, all in O(1).

**Pattern: stack with a per-level aggregate.** This is a prefix value (as in
[LC 238](LC%200238%20-%20Product%20of%20Array%20Except%20Self.md)) whose prefix
is the stack itself: `min[i] = min(value_i, min[i-1])`. Pushing extends the
prefix and popping un-extends it.

## My approach

Two parallel lists of equal length. `self.min[i]` = min of `stack[0..i]`.
Every operation is O(1); extra space is O(n).

~~~python
class MinStack(object):
    def __init__(self):
        self.stack = []
        self.min = []

    def push(self, value):
        self.stack.append(value)
        if len(self.min) == 0 or value < self.min[-1]:
            self.min.append(value)
        else:
            self.min.append(self.min[-1])

    def pop(self):
        self.stack.pop()
        self.min.pop()

    def top(self):
        return self.stack[-1]

    def getMin(self):
        return self.min[-1]
~~~

Trace for push 5, 2, 7, 2, then pop, pop:

~~~text
stack: 5  2  7  2        min: 5  2  2  2   → getMin 2
pop  : 5  2  7           min: 5  2  2      → getMin 2
pop  : 5  2              min: 5  2         → getMin 2
~~~

## Mistakes, in order

| # | What I did | Why it is wrong | Fix |
| --- | --- | --- | --- |
| 1 | `pop` as `self.stack = self.stack[:len-1]` | Slicing **copies** the list, so it is O(n) per pop | `list.pop()` is O(1) |
| 2 | `getMin` scans the whole stack | O(n) per call; together with mistake 1 this gave TLE | Store the running min per level |
| 3 | Idea: keep values in a set for O(1) lookup | A set has no order (`min(s)` still scans) and merges duplicates (push 2, push 2, pop → the 2 is gone) | Ordering needs a heap (O(log n)); LIFO removes the need for one |
| 4 | Idea: recompute the min on pop | If the popped value was the min, finding the new one needs a rescan, which is O(n) | Remember earlier mins instead of recomputing them |

## Mental model

- **LIFO means an earlier state never changes while it is buried.** A summary
  stored with a level stays valid until that level is popped. This works for any
  summary you can extend one step at a time (min, max, sum, count).
- **The data structure picks the operation cost.** Python list: `append`/`pop()`
  at the end O(1), slicing O(k), `pop(0)` and `insert(0, x)` O(n). A set: O(1)
  membership, no order, no duplicates.

## Next step

Space-saving variant: push onto the min stack only when `value <= current min`,
and pop from it only when the popped value equals its top. Before writing it,
answer this: why `<=` and not `<`? Hint: push 2, push 2, pop. Then try LC 716
(Max Stack, which also needs `popMax`) and LC 232 (Queue using two stacks). The
stack-with-aggregate idea also appears in the monotonic stack of LC 739 / 84.

## Evidence

Claude project chat "leetcoding", 2026-12-08. James pasted the TLE version and
the final version. He did not report LeetCode acceptance. Checked on Linux with
Python 3:

- The final version matched a list-based reference (`min(list)`) on 2,000 random
  sequences of 60 push/pop operations each, values −3..3 (duplicates included).
- With 3×10⁴ pushes and then 3×10⁴ pops, calling `getMin` after each operation:
  TLE version 26.3 s, final version 0.005 s (local timings).

The space-saving `<=` variant has not been written yet.
