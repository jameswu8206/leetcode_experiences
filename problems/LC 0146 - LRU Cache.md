---
type: experience
status: historical
updated: 2026-12-10
problem: 146
difficulty: Medium
pattern: hash map + recency order (ordered dict / doubly linked list)
result: solved-with-help
aliases: [LeetCode 146, LRU cache, LRUCache, least recently used, OrderedDict, next(iter(d)), dict insertion order, touch]
---
# LC 146: LRU Cache

Recency is a **total order over all keys**, not one "last key" variable, and
**every access** (`get` and `put`) moves the key to the newest end. A Python 3.7+
`dict` keeps insertion order, so it can be the map *and* the order: touch =
delete + reinsert, evict = delete the first key.

## Problem and pattern

Fixed-capacity cache with O(1) `get(key)` and `put(key, value)`; when full,
evict the least recently used key.

**Pattern: hash map + ordered structure.** The map gives O(1) lookup; the order
gives O(1) "who is oldest". Built-in form: ordered `dict` / `OrderedDict`.
Interview form: hash map from key to node of a doubly linked list.

## My approach

~~~python
class LRUCache:
    def __init__(self, capacity):
        self.size = capacity
        self.cache = {}

    def get(self, key):
        if key not in self.cache:
            return -1
        val = self.cache.pop(key)
        self.cache[key] = val                      # touch: move to newest end
        return val

    def put(self, key, value):
        if key in self.cache:
            del self.cache[key]                    # touch; no eviction, size unchanged
        elif len(self.cache) >= self.size:
            del self.cache[next(iter(self.cache))] # evict oldest (front)
        self.cache[key] = value
~~~

**How `next(iter(d))` finds the oldest:** `iter(d)` makes a cursor over the keys
in insertion order (nothing is copied); `next` takes the first one. Because every
access reinserts its key at the end, the front key is the one unused for longest.
`list(d)[0]` gives the same key but copies all keys, O(n). On an empty dict it
raises `StopIteration`; the "full" check prevents that.

O(1) average per op, O(capacity) space. (Inference, not checked in CPython
source: deletions leave placeholders in the dict's entry array that `iter` must
skip, so `next(iter(d))` is fast in practice but not a strict O(1) bound.
`OrderedDict` uses a linked list, so `popitem(last=False)` is true O(1).)

## Mistakes, in order

| # | What I did | Why it is wrong | Fix |
| --- | --- | --- | --- |
| 1 | `self.recent` = one key, deleted/reinserted only when `key == recent` | Recency is an order over all keys; that branch runs only when the key is already newest | Touch on every access |
| 2 | `get` did not reorder | A read is a use | Delete + reinsert in `get` |
| 3 | `d[k] = v` on an existing key | Assignment keeps the key's **old** position | Delete first, then insert |
| 4 | Hand-kept `occupied` counter, `+= 1` even on an update | Second source of truth drifts → evicts too early | `len(self.cache)` |
| 5 | Logic correct, still failed `[put 1, put 2, get 1, put 3, get 2]` (got `2`, expected `-1`) | Submitted as LeetCode **"Python" = 2.7** (`class LRUCache(object)` template): dicts are in hash-slot order, so small ints iterate ~sorted, touch puts a key back in the same slot, and `next(iter)` evicted `1` | Switch to **Python3** (dict order guaranteed from 3.7) |

## Mental model

~~~
insert 1, insert 2, get(1)   →  order [2, 1]
                                       ↑ next(iter(d)) = 2 = LRU
put(3) on a full cache       →  evict 2 → [1, 3]
~~~

The structure is a **queue of keys by last use** plus a map for lookup. Touch =
"move to back of the queue", evict = "pop front".

## Reshape and transfer

- **Wrong model:** "recency = the last key" and "assigning a key refreshes it".
- **Reshape:** one ordered container, one rule: *every access touches*. Size
  comes from the container, never a parallel counter.
- **Transfers to:** LFU cache (LC 460, order per frequency), LC 432 (all-O(1)
  structure), sliding-window "oldest element" problems, any design problem that
  pairs a map with an order (map → linked-list node).
- **Environment lesson:** when correct logic fails, check what it depends on
  (language version, ordering guarantees, int width).

## Next step

Rebuild with a **hash map + doubly linked list** (sentinel head and tail; map
stores `key → node`; touch = unlink + append before tail; evict = node after
head; store the key in the node so eviction can delete it from the map). Then
the same with `OrderedDict.move_to_end` / `popitem(last=False)`. Related: LC 460.

## Evidence

Claude project chat "leetcoding", 2026-12-10. James pasted four versions. Linux,
Python 3: the final logic matched an `OrderedDict` reference LRU on 20,000 random
operation sequences (capacity 1–5, 50 ops each). The Python 2 explanation was
traced by hand (no Python 2 interpreter available) and predicted LeetCode's
exact wrong output `[…,1,null,2,null,-1,3,4]`; James then switched to Python3
and it was accepted. The linked-list version has not been written yet.
