# LeetCode problem log template

Copy the block below into `problems/LC <4-digit number> - <Title>.md`
(for example `LC 0160 - Intersection of Two Linked Lists.md`; the zero padding
keeps the folder sorted). Keep each entry short: the goal is to remember **why**
the solution works and **which mistakes** to avoid next time, not to write a
tutorial. Omit a block that has nothing real in it.

```markdown
---
type: experience
status: historical
updated: YYYY-MM-DD
problem: <number>
difficulty: Easy | Medium | Hard
pattern: <one or two pattern names, same wording as the LeetCode map>
result: solved | solved-with-help | not-solved
aliases: [LeetCode <number>, <title>, <pattern terms>]
---
# LC <number>: <Title>

<One or two sentences: the reusable lesson from this problem.>

## Problem and pattern
<Task in one or two lines. The pattern, and the observation that makes it apply.>

## My approach
<Idea in plain words, why it is correct, time/space complexity, then the code.>

## Mistakes, in order
| # | What I did | Why it is wrong | Fix |
| --- | --- | --- | --- |

## Mental model
<The picture or rule that made it click. Link the concept page it belongs to.>

## Reshape and transfer
<Wrong or overcomplicated model → reshaped formulation (state, update, transition
for the special case) → other problems where the same reshape applies.>

## Next step
<The better or alternative solution to try next, as a hint (not the full code),
plus the related problems to do.>

## Evidence
<Date, where the session happened, what was run or checked, and what was not.>
```

After adding the file, add one row to the problem log table in
[the README](README.md), and a row to its pattern table if the
pattern is new. Then run `python3 tools/check_links.py`.
