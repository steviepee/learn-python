"""Lesson 01 exercises: names, objects, and mutation.

Replace each NotImplementedError with a real implementation, then run:

    pytest -q

Read each docstring carefully. Some of these are told to MUTATE the argument, some are
told to leave it alone and RETURN something new. The tests check both.
"""


def add_item(shopping_list, item):
    """MUTATE shopping_list by adding item to the end.

    Follows the stdlib convention: this changes the caller's list and returns None.
    """
    raise NotImplementedError


def with_item(shopping_list, item):
    """Return a NEW list containing everything in shopping_list plus item.

    The caller's list must be completely unchanged afterwards.
    """
    raise NotImplementedError


def add_tag(tags=None):
    """Return a list of tags with "urgent" appended.

    Called with no argument, this must return ["urgent"] EVERY time, no matter how many
    times it has been called before. This is the mutable-default trap from the lesson.
    """
    raise NotImplementedError


def merge_settings(defaults, overrides):
    """Return a NEW dict: defaults, with any keys from overrides replacing them.

    Neither input dict may be modified.
    """
    raise NotImplementedError


def duplicate_row(grid):
    """Return a NEW grid (list of lists) with the first row appended again at the end.

    Mutating a cell in the returned grid's LAST row must not affect its first row.
    Careful: this is the one where the obvious answer is wrong.
    """
    raise NotImplementedError
