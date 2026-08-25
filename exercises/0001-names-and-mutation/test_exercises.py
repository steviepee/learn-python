"""Tests for lesson 01. Run with: pytest -q"""

import pytest

from exercises import add_item, add_tag, duplicate_row, merge_settings, with_item


class TestAddItem:
    def test_appends_to_the_caller_list(self):
        basket = ["milk"]
        add_item(basket, "eggs")
        assert basket == ["milk", "eggs"], "add_item must mutate the list it was given"

    def test_returns_none(self):
        basket = ["milk"]
        result = add_item(basket, "eggs")
        assert result is None, (
            "A function that mutates its argument returns None, like list.sort(). "
            "Don't do both."
        )


class TestWithItem:
    def test_returns_list_with_item_added(self):
        assert with_item(["milk"], "eggs") == ["milk", "eggs"]

    def test_leaves_the_original_alone(self):
        basket = ["milk"]
        with_item(basket, "eggs")
        assert basket == ["milk"], (
            "with_item must not mutate its argument. If you used .append(), you changed "
            "the caller's list."
        )

    def test_result_is_a_different_object(self):
        basket = ["milk"]
        result = with_item(basket, "eggs")
        assert result is not basket, "The result must be a NEW list, not the same one back"


class TestAddTag:
    def test_first_call(self):
        assert add_tag() == ["urgent"]

    def test_does_not_accumulate_across_calls(self):
        add_tag()
        add_tag()
        assert add_tag() == ["urgent"], (
            "The default value is created once at def time. If you wrote tags=[], all "
            "three calls shared one list. Use tags=None and build the list inside."
        )

    def test_still_works_with_an_argument(self):
        assert add_tag(["backend"]) == ["backend", "urgent"]


class TestMergeSettings:
    def test_overrides_win(self):
        defaults = {"debug": False, "port": 8000}
        assert merge_settings(defaults, {"port": 9000}) == {"debug": False, "port": 9000}

    def test_keys_only_in_defaults_survive(self):
        assert merge_settings({"a": 1}, {"b": 2}) == {"a": 1, "b": 2}

    def test_does_not_mutate_defaults(self):
        defaults = {"debug": False}
        merge_settings(defaults, {"debug": True})
        assert defaults == {"debug": False}, (
            "defaults.update(overrides) mutates defaults. You need a new dict."
        )

    def test_does_not_mutate_overrides(self):
        overrides = {"debug": True}
        merge_settings({"a": 1}, overrides)
        assert overrides == {"debug": True}


class TestDuplicateRow:
    def test_appends_a_copy_of_the_first_row(self):
        assert duplicate_row([[1, 2], [3, 4]]) == [[1, 2], [3, 4], [1, 2]]

    def test_leaves_the_original_grid_alone(self):
        grid = [[1, 2], [3, 4]]
        duplicate_row(grid)
        assert grid == [[1, 2], [3, 4]]

    def test_rows_are_not_aliases_of_each_other(self):
        result = duplicate_row([[1, 2], [3, 4]])
        result[-1][0] = 99
        assert result[0] == [1, 2], (
            "The duplicated row is the SAME list object as the first row, so changing one "
            "changed both. grid[0] doesn't copy the row - it's another name for it. "
            "You need a copy of the row itself."
        )
