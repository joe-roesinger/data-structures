"""Spec: doubly linked list.

Module: ds.doubly_linked_list
Class: DoublyLinkedList, created empty with no arguments

Nodes have value, prev and next attributes. What prev and next hold at the
two ends of the list is your choice. Every operation uses O(1) extra space.

- append: add a value at the end and return its node. O(1).
- prepend: add a value at the front and return its node. O(1).
- delete: delete the first node equal to a value. Returns True if a node was
  deleted, False if the value wasn't found. O(n).
- delete_node: delete a given node. The caller guarantees that the node is
  currently in this list. O(1).
- reverse: reverse the list in place by relinking the nodes. Each node keeps
  its own value. O(n).
- Iterating yields the values from front to back. O(n) for a full pass.
  Separate iterators are independent.

Any value can be stored, including None.
"""

from itertools import islice

import pytest

from ds.doubly_linked_list import DoublyLinkedList


MAX_ITEMS = 10_000


def to_list(items):
    """Return the values as a list, failing if the links form a cycle."""
    values = list(islice(items, MAX_ITEMS + 1))
    assert len(values) <= MAX_ITEMS, "too many values: is there a cycle?"
    return values


def build(values):
    """Return a list holding values, plus its nodes in order."""
    result = DoublyLinkedList()
    nodes = [result.append(value) for value in values]
    return result, nodes


def assert_linked(nodes):
    """Check the links between neighbours, in both directions.

    The outer ends aren't checked, since those depend on your design.
    """
    for left, right in zip(nodes, nodes[1:]):
        assert left.next is right
        assert right.prev is left


def test_empty_list_iterates_nothing():
    assert to_list(DoublyLinkedList()) == []


def test_empty_list_delete_returns_false():
    assert DoublyLinkedList().delete(1) is False


def test_empty_list_reverse_then_append():
    items = DoublyLinkedList()
    items.reverse()
    assert to_list(items) == []
    items.append(1)
    assert to_list(items) == [1]


def test_append_keeps_order_and_links():
    items, nodes = build([1, 2, 3])
    assert to_list(items) == [1, 2, 3]
    assert [node.value for node in nodes] == [1, 2, 3]
    assert_linked(nodes)


def test_prepend_keeps_order_and_links():
    items = DoublyLinkedList()
    nodes = [items.prepend(value) for value in [1, 2, 3]]
    assert to_list(items) == [3, 2, 1]
    assert_linked(nodes[::-1])


def test_prepend_to_empty_then_append():
    items = DoublyLinkedList()
    middle = items.prepend(1)
    back = items.append(2)
    front = items.prepend(0)
    assert to_list(items) == [0, 1, 2]
    assert_linked([front, middle, back])


@pytest.mark.parametrize("index", [0, 1, 2], ids=["front", "middle", "back"])
@pytest.mark.parametrize("by_node", [False, True], ids=["by_value", "by_node"])
def test_delete_then_add_at_both_ends(index, by_node):
    items, nodes = build([1, 2, 3])
    removed = nodes.pop(index)
    if by_node:
        items.delete_node(removed)
    else:
        assert items.delete(removed.value) is True
    assert to_list(items) == [node.value for node in nodes]
    assert_linked(nodes)

    back = items.append(4)
    front = items.prepend(0)
    nodes = [front, *nodes, back]
    assert to_list(items) == [node.value for node in nodes]
    assert_linked(nodes)


@pytest.mark.parametrize("by_node", [False, True], ids=["by_value", "by_node"])
def test_delete_only_element_then_add_at_both_ends(by_node):
    items, [only] = build([1])
    if by_node:
        items.delete_node(only)
    else:
        assert items.delete(1) is True
    assert to_list(items) == []

    front = items.prepend(2)
    back = items.append(3)
    assert to_list(items) == [2, 3]
    assert_linked([front, back])


def test_delete_missing_value_changes_nothing():
    items, nodes = build([1, 2])
    assert items.delete(9) is False
    assert to_list(items) == [1, 2]
    assert_linked(nodes)


def test_delete_removes_only_first_match():
    items, [a, _, c, d] = build([1, 2, 1, 2])
    assert items.delete(2) is True
    assert to_list(items) == [1, 1, 2]
    assert_linked([a, c, d])


def test_delete_node_removes_that_node_not_an_equal_value():
    items, [a, b, last] = build(["x", "y", "x"])
    items.delete_node(last)
    assert to_list(items) == ["x", "y"]
    assert_linked([a, b])


def test_delete_every_node_one_by_one():
    items, nodes = build([1, 2, 3, 4])
    for index in [1, 0, 1, 0]:
        items.delete_node(nodes.pop(index))
        assert to_list(items) == [node.value for node in nodes]
        assert_linked(nodes)


@pytest.mark.parametrize("value", [None, 0, "", False])
def test_falsy_values_are_stored_and_deleted(value):
    items, _ = build(["a", value, "b"])
    assert to_list(items) == ["a", value, "b"]
    assert items.delete(value) is True
    assert to_list(items) == ["a", "b"]


@pytest.mark.parametrize("values", [[1], [1, 2], [1, 2, 3, 4]])
def test_reverse_relinks_nodes_then_add_at_both_ends(values):
    items, nodes = build(values)
    items.reverse()
    nodes.reverse()
    assert to_list(items) == values[::-1]
    assert [node.value for node in nodes] == values[::-1]
    assert_linked(nodes)

    back = items.append("back")
    front = items.prepend("front")
    assert to_list(items) == ["front", *values[::-1], "back"]
    assert_linked([front, *nodes, back])


def test_delete_node_after_reverse():
    items, [a, b, c] = build([1, 2, 3])
    items.reverse()
    items.delete_node(c)
    assert to_list(items) == [2, 1]
    items.delete_node(a)
    assert to_list(items) == [2]
    items.delete_node(b)
    assert to_list(items) == []


def test_separate_iterators_are_independent():
    items, _ = build([1, 2])
    first, second = iter(items), iter(items)
    assert next(first) == 1
    assert next(first) == 2
    assert next(second) == 1


def test_long_list_does_not_hit_recursion_limit():
    items, _ = build(range(5_000))
    items.reverse()
    assert to_list(items) == list(range(4_999, -1, -1))
    assert items.delete(0) is True
    assert items.delete(-1) is False
