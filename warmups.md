# Warm-up answers

Make your prediction in the exercise, then open its question below to check it. Each answer explains the example. Use pytest to check your implementation.

## Exercise 01

<details>
<summary>Function defaults · What do the two calls print in the original starter?</summary>

The first prints `['start']`. The second prints `['start', 'stop']`. Both calls append to the same default list. After your fix, the second call prints `['stop']`.

</details>

## Exercise 04

<details>
<summary>Replay a cache trace · What gets read and which key gets evicted?</summary>

`reads = [1]` and `evictions = ["B"]`. The only read, `get A`, returns 1 and makes A the most recently used key. When C arrives, B has gone the longest without being used.

</details>

## Exercise 05

<details>
<summary>Slice a window · Which characters are within one position of index 2?</summary>

`"bcd"`. In `"abcd"`, index 2 holds `c`. Its neighbors are `b` and `d`.

</details>

## Exercise 06

<details>
<summary>Unpack a record · What tags remain after the two required fields?</summary>

`[]`. Both fields are used for the run ID and score.

</details>

## Exercise 07

<details>
<summary>Update named options · What happens if you omit limit?</summary>

`{"limit": 5}`. Omitting the option keeps its current value. Passing `limit=None` explicitly changes that value to `None`.

</details>

## Exercise 08

<details>
<summary>Rank tied results · Which record comes first when both times are 8?</summary>

`[("z", 1, 8), ("a", 1, 8)]`. Both scores and both times match, so the records keep their arrival order.

</details>

## Exercise 12

<details>
<summary>Manage a resource · When do open and close run if writing fails?</summary>

Entering the `with` block calls `open_log()`. If `write()` raises, Python exits the block and the manager calls `log.close()` once. If closing succeeds, the caller receives the original write exception.

</details>

## Exercise 13

<details>
<summary>Separate run histories · What do the two snapshots contain in the original starter?</summary>

Both return `("started",)`. The starter defines one event list on the class, so recording through `a` also changes what `b` sees. After the fix, `b.snapshot()` returns `()`.

</details>

## Exercise 14

<details>
<summary>Identify records by value · What does the lookup return once RunKey meets the exercise requirements?</summary>

It returns `2`. Both keys have scenario `"forest"` and seed `7`, so the dictionary finds the same entry.

</details>

## Exercise 15

<details>
<summary>Repeat a traversal · What do the three calls to next return?</summary>

`"a"`, `"b"`, then `"a"`. The first two calls advance `first`. The last call reads from `second` for the first time.

</details>

## Exercise 16

<details>
<summary>Merge two streams · In what order do the four labels appear?</summary>

`"z", "a", "b", "y"`. At time 2 the left event (`"z"`) goes first. The remaining events arrive at times 3 and 4.

</details>

## Exercise 17

<details>
<summary>Check nested brackets · Is ([)] balanced?</summary>

`False`. When `)` appears, the most recent unmatched opening bracket is `[`. It requires `]`.

</details>

## Exercise 18

<details>
<summary>Find a shortest path · Which path wins when a also points directly to c?</summary>

`["a", "c"]`. The direct path takes one edge. Going through `b` takes two.

</details>

## Exercise 19

<details>
<summary>Locate an insertion point · Where does 6 belong? What does an empty input return?</summary>

The answers are `3` and `0`. In `[2, 5, 5, 9]`, index 3 holds 9, the first value at least 6. In an empty sequence, the first insertion position is 0.

</details>

## Exercise 20

<details>
<summary>Serve jobs by priority · Which of the three jobs comes out first?</summary>

The order is `{"id": "b"}`, the new priority-1 job, then `{"id": "a"}`. The two priority-1 jobs go first in arrival order. Job `a` has priority 3.

</details>

## Exercise 21

<details>
<summary>Count recurring events · Which label comes first when both occur twice?</summary>

Whichever label appeared first in the input. In `["retry", "ok", "ok", "retry"]`, that is `"retry"`, so a limit of 1 gives `[("retry", 2)]`.

</details>
