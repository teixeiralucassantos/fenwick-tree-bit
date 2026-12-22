"""A Fenwick tree (Binary Indexed Tree) built from scratch: supports
point updates and prefix-sum queries in O(log n), using the
low-bit trick (`i & -i`) to walk only the O(log n) tree nodes that
actually cover a given index, rather than the O(n) per operation a
naive running-sum array would need for updates."""

from __future__ import annotations

__all__ = ["FenwickTree"]


class FenwickTree:
    def __init__(self, size: int) -> None:
        if size < 1:
            raise ValueError("size must be at least 1")
        self.size = size
        self._tree = [0] * (size + 1)  # 1-indexed internally

    @classmethod
    def from_values(cls, values: list[int]) -> "FenwickTree":
        tree = cls(len(values))
        for index, value in enumerate(values):
            tree.add(index, value)
        return tree

    def add(self, index: int, delta: int) -> None:
        """Adds `delta` to the value at `index` (0-indexed from the
        caller's perspective)."""
        if not 0 <= index < self.size:
            raise IndexError(f"index {index} out of range for size {self.size}")

        i = index + 1  # convert to this tree's internal 1-indexing
        while i <= self.size:
            self._tree[i] += delta
            # `i & -i` isolates the lowest set bit of i, which is
            # exactly the size of the range this tree node is
            # responsible for - adding it steps to the next node
            # whose range also covers this index, walking only the
            # O(log n) ancestors that need updating rather than
            # every single array slot.
            i += i & -i

    def prefix_sum(self, index: int) -> int:
        """The sum of all values at positions `0..index` inclusive
        (0-indexed)."""
        if not -1 <= index < self.size:
            raise IndexError(f"index {index} out of range for size {self.size}")
        if index == -1:
            return 0

        i = index + 1
        total = 0
        while i > 0:
            total += self._tree[i]
            # Subtracting the lowest set bit walks back toward the
            # start of the array, visiting exactly the O(log n)
            # tree nodes whose combined ranges reconstruct the
            # requested prefix sum.
            i -= i & -i
        return total

    def range_sum(self, start: int, end: int) -> int:
        """The sum of values in the inclusive range `[start, end]`,
        computed as the difference of two prefix sums - this is
        what makes range queries just as cheap as prefix queries,
        rather than needing a separate dedicated algorithm."""
        if not 0 <= start <= end < self.size:
            raise IndexError(f"range [{start}, {end}] out of bounds for size {self.size}")
        return self.prefix_sum(end) - self.prefix_sum(start - 1)
