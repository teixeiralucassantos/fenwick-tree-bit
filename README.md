# fenwick-tree-bit

A Fenwick tree (Binary Indexed Tree) built entirely from scratch:
supports point updates and prefix/range-sum queries both in
O(log n), useful whenever a sequence of numbers needs frequent
individual corrections alongside frequent range-sum lookups (daily
sales totals, running statistics, cumulative counts).

## Decisions worth knowing

- **Both `add` and `prefix_sum` rely on the `i & -i` low-bit trick**
  to walk only the O(log n) tree nodes relevant to a given index,
  rather than updating or summing every element between index
  boundaries directly. This is the entire reason a Fenwick tree
  beats a naive running-sum array: updates there are O(n) (every
  later cumulative total must shift), while here they're O(log n).
- **`range_sum` is implemented as the difference of two prefix
  sums**, rather than as a separate, dedicated range-query
  algorithm - since `range_sum(a, b) == prefix_sum(b) - prefix_sum(a-1)`
  always holds for any correctly maintained running total, reusing
  `prefix_sum` keeps the implementation simpler without giving up
  any performance.
- **Correctness is verified by cross-checking against a simple,
  obviously-correct plain-array reference implementation** across
  many random sequences of interleaved updates and queries, rather
  than only a handful of hand-picked examples - the only practical
  way to be confident the low-bit traversal logic handles every
  index pattern correctly.

## Usage

```python
from fenwick_tree_bit import FenwickTree

tree = FenwickTree.from_values([120, 95, 150, 200, 80])
tree.prefix_sum(2)     # sum of indices 0..2
tree.range_sum(1, 3)   # sum of indices 1..3
tree.add(0, 50)        # correct index 0's value by +50
```

## Tests

`pytest` (11 tests) plus an end-to-end demo: tracking daily sales
figures with range queries, correcting a value after the fact and
confirming totals update correctly, and 100 random sequences of 100
operations each all matching a brute-force array reference.

- `test_many_random_sequences_of_operations_match_a_naive_array`
  and the demo's larger-scale version are the strongest available
  correctness checks - direct agreement with an obviously-correct
  reference across thousands of randomly interleaved operations.

## Known limitations

- This Fenwick tree supports sum queries only; range minimum/maximum
  queries need a different data structure (like a segment tree)
  that supports non-invertible operations, since the
  difference-of-prefixes trick used for `range_sum` only works for
  invertible operations like addition.
- The tree's size is fixed at construction; there is no way to grow
  or shrink it afterward without building a new one.
