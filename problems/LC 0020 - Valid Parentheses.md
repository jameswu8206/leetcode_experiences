---
type: experience
status: historical
updated: 2026-12-23
problem: 20
difficulty: Easy
pattern: stack of open brackets (top = the only one that may close next)
result: solved-with-help
aliases: [LeetCode 20, valid parentheses, isValid, bracket matching, stack matching]
---
# LC 20: Valid Parentheses

The top of the stack is the most recent bracket still open, and the only one the next
closer may match. Every matching problem fails in the same **three ways**: wrong
match, nothing to match, leftovers.

## Problem and pattern

Decide whether a string of `()[]{}` is correctly nested. **Pattern: stack**, because the
last bracket opened must be the first one closed (`"([)]"` fails: at `)` the top is `[`).

## My approach

Accepted version, my own structure: a stack of indices (`wall`, from
[LC 32](LC%200032%20-%20Longest%20Valid%20Parentheses.md)), one branch per closer.
O(n) time and space.

~~~python
wall = []
for i in range(len(s)):
    if s[i] in "({[":
        wall.append(i)
    elif s[i] == ")":
        if not wall:                  # nothing to match
            return False
        if s[wall.pop()] != "(":      # wrong match
            return False
    elif s[i] == "]":
        if not wall:
            return False
        if s[wall.pop()] != "[":
            return False
    elif s[i] == "}":
        if not wall:
            return False
        if s[wall.pop()] != "{":
            return False
if wall:                              # leftovers
    return False
return True
~~~

## Mistakes, in order

| # | What I did | Why it is wrong | Fix |
| --- | --- | --- | --- |
| 1 | `i == "["` | Index compared with a character: always `False`, so `[` and `{` were never pushed | `s[i] in "({["` |
| 2 | `}` branch compared the popped char with `"}"` | Must match the opener; `"{}"` → `False` | `"{"` |
| 3 | `pop()` without a check | `")"` → `IndexError` | `if not wall: return False` |
| 4 | `return True` at the end | `"("` leaves an open bracket | Return `False` if `wall` is not empty |

## Reshape and transfer

- **Same idea, less repetition:** the three closer branches differ only in one
  character, so that difference can be data: `pair = {")": "(", "]": "[", "}": "{"}`
  and one branch. Mistake 2 came from copying a branch.
- **Store what the answer needs:** LC 32 measures lengths, so it needs indices; here only
  the bracket type matters, so characters are enough.
- **Transfers to:** LC 1249 (indices of the brackets to delete), 32, 394, 84.

## Next step

Write the `pair` version from a blank page, then LC 1249.

## Evidence

Claude project chat "leetcoding", 2026-12-23. James pasted a first version with mistakes
1–4 and then this one, reported as working. The fixes for 1 and 2 were pointed out, 3
and 4 came from hints. Checked on Linux with Python 3: matched a remove-pairs brute
force on all 335,922 bracket strings of length 1–7.
