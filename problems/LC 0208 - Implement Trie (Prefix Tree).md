---
type: experience
status: historical
updated: 2026-12-06
problem: 208
difficulty: Medium
pattern: trie (prefix tree); dict of children + end flag
result: solved-with-help
aliases: [LeetCode 208, implement trie, prefix tree, Trie, TrieNode, startsWith, prefix search]
---
# LC 208: Implement Trie (Prefix Tree)

A list of words answers "is this word here?" by comparing against **every** word.
A trie stores **shared prefixes once**, so a lookup walks one path whose length is
the query length, however many words are stored. Each node needs only two
things: a dict `char → child node`, and an `is_end` flag.

## Problem and pattern

Design `insert(word)`, `search(word)` (exact word stored?) and
`startsWith(prefix)` (any stored word begins with it?). Up to 3×10⁴ calls in total.

**Pattern: trie.** A hash `set` fixes `search` but cannot answer `startsWith`.
A hash only tests exact keys, and it cannot tell you whether some key *begins
with* a string. The tree exists for the prefix question.

~~~text
after insert "app", "apple", "apt":

root
 └─ a
     └─ p
         ├─ p  (end ✓)        ← "app"
         │   └─ l
         │       └─ e (end ✓) ← "apple"
         └─ t  (end ✓)        ← "apt"
~~~

`"app"` the word and `"app"` the prefix of `"apple"` walk the **same** path. Only
`is_end` tells them apart, and that flag is the whole difference between `search`
and `startsWith`.

## My approach

Walk from the root with a **local cursor** `node`, one char at a time. `insert`
creates a missing child, then marks only the last node as an end. `search` and
`startsWith` follow the same walk and return `False` the moment a child is
missing. At the end, `search` returns `node.is_end` and `startsWith` returns `True`.

| op | list version (attempt 1) | trie |
| --- | --- | --- |
| `insert` | O(L) | O(L) |
| `search` | O(N·L) | O(L) |
| `startsWith` | O(N·P) | O(P) |

N = words stored, L = word length, P = prefix length. Space for the trie is
O(total characters inserted) in the worst case, and shared prefixes reduce it.

My accepted code (my `search` ended in `if node.is_end: return True else: return
False`; shortened here to the equivalent `return node.is_end`):

~~~python
class TrieNode:
    def __init__(self):
        self.child = {}        # char -> TrieNode
        self.is_end = False

class Trie(object):
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word):
        node = self.root                   # local cursor; self.root never moves
        for ch in word:
            if ch not in node.child:
                node.child[ch] = TrieNode()
            node = node.child[ch]
        node.is_end = True                 # only the last node, only ever True

    def search(self, word):
        node = self.root
        for ch in word:
            if ch not in node.child:
                return False
            node = node.child[ch]
        return node.is_end

    def startsWith(self, prefix):
        node = self.root
        for ch in prefix:
            if ch not in node.child:
                return False
            node = node.child[ch]
        return True
~~~

## Mistakes, in order

| # | What I did | Why it is wrong | Fix |
| --- | --- | --- | --- |
| 1 | Stored words in a list; `search` and `startsWith` scan every word | Correct and accepted, but O(N·L) per query. 1.5×10⁴ inserts then 1.5×10⁴ searches took 6.96 s, against 0.06 s for the trie | Share prefixes in a tree |
| 2 | Moved `self.root = self.root.child[j]` while walking | The trie's only entry point moves. After `insert("app")`, root is the last `p`, so `search("app")` starts there and fails | Local cursor `node = self.root` |
| 3 | Set `is_end = False` on every node that was not the last | Erases words stored earlier: `insert("app")`, then `insert("apple")` passes the last `p` at i=2 and clears its flag, so `search("app")` → `False` (reproduced) | `insert` only ever sets `True`; nodes start at `False` |
| 4 | `if (word[i] == child[j] for j in range(...))` | A generator expression is an object, and objects are truthy, so the `if` is always true. `j` does not exist outside it | `if ch in node.child:` (O(1) dict membership) |
| 5 | `child.append(word[i])`, `child[-1]` | `child` is a dict (no `.append`), and the stored value was a char instead of a node. The char is the **key**, a `TrieNode` is the **value** | `node.child[ch] = TrieNode()` |
| 6 | `for j in len(...)`, `if (node.is_end)` without `:` | `TypeError` (an int is not iterable); `SyntaxError` | Gone after fixes 4 and 5 |

## Mental model

- **Key = edge label, value = next node.** The dict is what makes each step O(1).
  A list of children would need a scan at every level.
- **The structure's handle never moves.** Walk with a local cursor, the same rule
  as `p = head` for a linked list.
- **A flag that marks "something ends here" is only ever set, never cleared by an
  unrelated insert.** Clearing it on the way down destroys information that other
  words own.
- **Set vs trie:** an exact-match question → hash set. A prefix question → trie.

## Next step

Refactor: the two walks in `search` and `startsWith` are identical. Write
`_walk(s)` that returns the landing node, or `None` if the path breaks; then both
methods become one line each.

Related, in order: LC 211 (Design Add and Search Words: `.` wildcard → DFS over
all children), LC 648 (Replace Words: stop at the first `is_end` on the walk),
LC 1268 (Search Suggestions System: autocomplete), then LC 212 (Word Search II:
trie + grid backtracking).

## Reuse this lesson

When many queries ask whether something **starts with**, autocompletes, or
**matches a prefix** of a fixed word set, build a trie once and walk it per
query. When the question is only exact membership, a `set` is simpler. Section
index: [LeetCode map](../README.md).

## Evidence

Claude project chat "leetcoding", 2026-12-06. James pasted three versions (list,
broken first trie, accepted trie). He reported the list and the final trie as
accepted on LeetCode; the submission pages were not seen. Checked on Linux with
Python 3:

- Final code: the example set (`search("app")` True, `search("ap")` False,
  `startsWith("ap")` True, `search("apples")` False), and 0 mismatches against
  the list version on 2 000 random op sequences over the alphabet `ab`.
- Mistake 3 reproduced with a variant that sets `is_end = (i == last)`.
- Timing (mistake 1): 1.5×10⁴ random length-10 inserts followed by 1.5×10⁴
  missing-word searches: list 6.96 s, trie 0.06 s.

The `_walk` refactor has not been written by James yet.
