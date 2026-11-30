"""Spec: singly linked list.

Module: ds.singly_linked_list
Class: SinglyLinkedList, created empty with no arguments

Every operation uses O(1) extra space.

- append: add a value at the end. O(1).
- prepend: add a value at the front. O(1).
- delete: delete the first node equal to a value. Returns True if a node was
  deleted, False if the value wasn't found. O(n).
- reverse: reverse the list in place. O(n).
- Iterating yields the values from front to back. O(n) for a full pass.
  Separate iterators are independent.

Any value can be stored, including None.
"""

from itertools import islice

import pytest

from ds.singly_linked_list import SinglyLinkedList


MAX_ITEMS = 10_000


def to_list(items):
    """Return the values as a list, failing if the links form a cycle."""
    values = list(islice(items, MAX_ITEMS + 1))
    assert len(values) <= MAX_ITEMS, "too many values: is there a cycle?"
    return values


def build(values):
    result = SinglyLinkedList()
    for value in values:
        result.append(value)
    return result


def test_empty_list_iterates_nothing():
    assert to_list(SinglyLinkedList()) == []


def test_empty_list_delete_returns_false():
    assert SinglyLinkedList().delete(1) is False


def test_empty_list_reverse_then_append():
    items = SinglyLinkedList()
    items.reverse()
    assert to_list(items) == []
    items.append(1)
    assert to_list(items) == [1]


def test_append_keeps_order():
    assert list(build([1, 2, 3])) == [1, 2, 3]


def test_prepend_puts_value_first():
    items = SinglyLinkedList()
    for value in [1, 2, 3]:
        items.prepend(value)
    assert to_list(items) == [3, 2, 1]


def test_prepend_to_empty_then_append():
    items = SinglyLinkedList()
    items.prepend(1)
    items.append(2)
    items.prepend(0)
    assert to_list(items) == [0, 1, 2]


@pytest.mark.parametrize(
    ("target", "expected"),
    [(1, [2, 3]), (2, [1, 3]), (3, [1, 2])],
    ids=["front", "middle", "back"],
)
def test_delete_then_add_at_both_ends(target, expected):
    items = build([1, 2, 3])
    assert items.delete(target) is True
    assert to_list(items) == expected
    items.append(4)
    items.prepend(0)
    assert to_list(items) == [0, *expected, 4]


def test_delete_only_element_then_append():
    items = build([1])
    assert items.delete(1) is True
    assert to_list(items) == []
    items.append(2)
    assert to_list(items) == [2]


def test_delete_only_element_then_prepend_and_append():
    items = build([1])
    assert items.delete(1) is True
    items.prepend(2)
    items.append(3)
    assert to_list(items) == [2, 3]


def test_delete_missing_value_changes_nothing():
    items = build([1, 2])
    assert items.delete(9) is False
    assert to_list(items) == [1, 2]


def test_delete_removes_only_first_match():
    items = build([1, 2, 1, 2])
    assert items.delete(2) is True
    assert to_list(items) == [1, 1, 2]


@pytest.mark.parametrize("value", [None, 0, "", False])
def test_falsy_values_are_stored_and_deleted(value):
    items = build(["a", value, "b"])
    assert to_list(items) == ["a", value, "b"]
    assert items.delete(value) is True
    assert to_list(items) == ["a", "b"]


@pytest.mark.parametrize("values", [[1], [1, 2], [1, 2, 3, 4]])
def test_reverse_then_add_at_both_ends(values):
    items = build(values)
    items.reverse()
    expected = values[::-1]
    assert to_list(items) == expected
    items.append("back")
    items.prepend("front")
    assert to_list(items) == ["front", *expected, "back"]


def test_reverse_twice_restores_order():
    items = build([1, 2, 3])
    items.reverse()
    items.reverse()
    assert to_list(items) == [1, 2, 3]


def test_separate_iterators_are_independent():
    items = build([1, 2])
    first, second = iter(items), iter(items)
    assert next(first) == 1
    assert next(first) == 2
    assert next(second) == 1


def test_long_list_does_not_hit_recursion_limit():
    items = build(range(5_000))
    items.reverse()
    assert to_list(items) == list(range(4_999, -1, -1))
    assert items.delete(0) is True
    assert items.delete(-1) is False
