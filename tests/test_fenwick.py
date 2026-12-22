import random

import pytest

from fenwick_tree_bit import FenwickTree


class TestConstruction:
    def test_size_less_than_one_raises(self):
        with pytest.raises(ValueError):
            FenwickTree(0)

    def test_from_values_builds_a_tree_matching_the_initial_array(self):
        tree = FenwickTree.from_values([1, 2, 3, 4])
        assert tree.prefix_sum(3) == 10


class TestPrefixSum:
    def test_prefix_sum_of_index_minus_one_is_zero(self):
        tree = FenwickTree.from_values([1, 2, 3])
        assert tree.prefix_sum(-1) == 0

    def test_prefix_sum_matches_a_simple_running_total(self):
        values = [1, 2, 3, 4, 5, 6, 7, 8]
        tree = FenwickTree.from_values(values)
        for i in range(len(values)):
            assert tree.prefix_sum(i) == sum(values[: i + 1])

    def test_an_out_of_range_index_raises(self):
        tree = FenwickTree.from_values([1, 2, 3])
        with pytest.raises(IndexError):
            tree.prefix_sum(3)


class TestRangeSum:
    def test_range_sum_matches_a_simple_slice_sum(self):
        values = [1, 2, 3, 4, 5, 6, 7, 8]
        tree = FenwickTree.from_values(values)
        assert tree.range_sum(2, 5) == sum(values[2:6])

    def test_a_single_element_range_equals_that_elements_value(self):
        tree = FenwickTree.from_values([10, 20, 30])
        assert tree.range_sum(1, 1) == 20

    def test_start_greater_than_end_raises(self):
        tree = FenwickTree.from_values([1, 2, 3])
        with pytest.raises(IndexError):
            tree.range_sum(2, 0)


class TestAdd:
    def test_adding_a_delta_changes_subsequent_prefix_sums(self):
        tree = FenwickTree.from_values([1, 1, 1, 1])
        tree.add(0, 10)
        assert tree.prefix_sum(0) == 11
        assert tree.prefix_sum(3) == 14

    def test_an_out_of_range_index_raises(self):
        tree = FenwickTree.from_values([1, 2, 3])
        with pytest.raises(IndexError):
            tree.add(5, 1)


class TestRandomStressAgainstBruteForce:
    def test_many_random_sequences_of_operations_match_a_naive_array(self):
        """The core correctness check for a Fenwick tree: across
        many random sequences of point updates and prefix/range
        queries, the results must always match a simple, obviously
        correct (if slower) plain-array implementation - this is
        the only way to be confident the low-bit traversal logic is
        implemented correctly for every possible index pattern,
        not just a few hand-picked examples."""
        rng = random.Random(1)
        for _ in range(50):
            n = rng.randint(1, 30)
            naive = [rng.randint(-10, 10) for _ in range(n)]
            tree = FenwickTree.from_values(naive)

            for _ in range(50):
                operation = rng.choice(["add", "prefix", "range"])
                if operation == "add":
                    index = rng.randrange(n)
                    delta = rng.randint(-5, 5)
                    naive[index] += delta
                    tree.add(index, delta)
                elif operation == "prefix":
                    index = rng.randrange(-1, n)
                    assert tree.prefix_sum(index) == sum(naive[: index + 1])
                else:
                    start = rng.randrange(n)
                    end = rng.randrange(start, n)
                    assert tree.range_sum(start, end) == sum(naive[start : end + 1])
