---
type: experience
status: historical
updated: 2026-12-26
problem: 11
difficulty: Medium
pattern: Two pointers from both ends; each move eliminates pairs
result: solved-with-help
aliases: [LeetCode 11, container with most water, maxArea, two pointers, converging pointers, elimination, dominance]
---
# LC 11: Container With Most Water

Two pointers is a way to **throw away pairs safely**, not a way to search for a
tall bar. Each move must come with a reason why everything it skips cannot win.

## Problem and pattern

Pick two bars `i < j` to maximise `min(height[i], height[j]) * (j - i)`.

**Pattern:** converging two pointers. Start at the widest pair, so every later
pair is narrower and can only win with a higher limiting bar.

## My approach

I got the recipe from a short video (move the shorter side until the pointers
meet), coded it, then worked out why it is correct.

~~~python
def maxArea(self, height):
    best, i, j = 0, 0, len(height) - 1
    while i < j:
        best = max(best, min(height[i], height[j]) * (j - i))
        if height[i] < height[j]:
            i += 1
        else:
            j -= 1
    return best
~~~

**Why it is safe.** Say `height[i]` is the shorter bar. Keep `i` and pair it with
any bar further in: the width shrinks, and the height is still at most
`height[i]`. So `(i, j)` is already the best pair `i` can still make, and `i` can
be dropped. O(n) time, O(1) space; brute force is O(n²).

## Mistakes, in order

| # | What I did | Why it is wrong | Fix |
| --- | --- | --- | --- |
| 1 | Had the rule without a reason | Cannot defend it, or adapt it to a new problem | Ask what each move discards and why that is safe |
| 2 | First explanation: the height depends on the smaller bar, so moving a side can only lower it, whichever bar it is | Only true when the **shorter bar stays**. If the shorter bar moves, the limit can rise. The shrinking width was also left out | Name the bar that stays: "keep the shorter one → height capped, width smaller" |

## Mental model

All pairs form a table; one move deletes a whole group of them.

~~~
height = [1,8,6,2,5,4,8,3,7]    i=0 (1), j=8 (7): area 1*8 = 8
keep i=0, any other j:  areas 7 6 5 4 3 2 1    all below 8
→ i += 1 deletes 7 pairs without checking them
~~~

**Tie (`height[i] == height[j]`):** either pointer may move. Both bars are the
limit, so neither can do better with an inner partner. A better pair must use two
inner bars, and those are still in range.

## Reshape and transfer

- **Overcomplicated or missing model:** "search for taller bars" describes the
  movement, not the proof.
- **Reshape:** state = the range `[i, j]` still alive, plus `best`. Transition =
  drop the bar whose best remaining pair has just been recorded.
- **Transfers to:** LC 167 (sorted Two Sum: sum too small → the left value fails
  with every remaining partner, drop it), 15 (3Sum: fix one, then 167), 42
  (Trapping Rain Water: the side with the lower max is already decided).

## Review, 2026-12-26: solved with no hints

Same algorithm as December 16, written again in one paste: shorter side moves, `else`
covers the tie, area measured before the move. The code came back; the **why** was not
restated this time, so say it aloud at the next review.

## Next step

LC 167 without looking. Before coding, finish the sentence: "if the sum is too
small, I can delete ___ because ___". Then 15 and 42.

## Evidence

Claude project chat "leetcoding", 2026-12-16. Idea from a short video; the
height-cap argument is James's, while the width half and the tie case were
completed in review. Python 3: his version matched brute force on 20,000 random
arrays (length 2–12, heights 0–8), with either pointer moved on ties. Moving the
taller bar instead failed on 12,031 of them, e.g. `[1,8,8,1]` → 3, correct 8.
The LeetCode submission result was not recorded.

Review, same project chat, 2026-12-26: one pasted version, no hints. Python 3: it matched
brute force on 20,000 random arrays (length 2–12, heights 0–8).
