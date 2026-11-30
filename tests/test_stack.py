"""Spec: last-in, first-out stack backed by a Python list.

Module: ds.stack
Class: Stack, created empty with no arguments

- push: add a value to the top. Amortized O(1).
- pop: remove and return the top value. Raises IndexError if the stack is
  empty. Amortized O(1).
- peek: return the top value without removing it. Raises IndexError if the
  stack is empty. O(1).

Any value can be stored, including None.
"""

import pytest

from ds.stack import Stack


@pytest.mark.parametrize("operation", ["pop", "peek"])
def test_empty_stack_raises(operation):
    with pytest.raises(IndexError):
        getattr(Stack(), operation)()


def test_single_element():
    stack = Stack()
    stack.push(1)
    assert stack.peek() == 1
    assert stack.pop() == 1
    with pytest.raises(IndexError):
        stack.pop()


def test_pop_returns_last_in_first_out():
    stack = Stack()
    for value in [1, 2, 3]:
        stack.push(value)
    assert [stack.pop() for _ in range(3)] == [3, 2, 1]


def test_peek_does_not_remove():
    stack = Stack()
    stack.push(1)
    stack.push(2)
    assert stack.peek() == 2
    assert stack.peek() == 2
    assert stack.pop() == 2
    assert stack.peek() == 1


def test_interleaved_push_and_pop():
    stack = Stack()
    stack.push(1)
    stack.push(2)
    assert stack.pop() == 2
    stack.push(3)
    assert stack.pop() == 3
    assert stack.pop() == 1


def test_usable_after_failed_pop():
    stack = Stack()
    with pytest.raises(IndexError):
        stack.pop()
    stack.push(1)
    assert stack.pop() == 1


@pytest.mark.parametrize("value", [None, 0, "", False])
def test_falsy_values(value):
    stack = Stack()
    stack.push(value)
    assert stack.peek() is value
    assert stack.pop() is value


def test_stacks_do_not_share_storage():
    first, second = Stack(), Stack()
    first.push(1)
    with pytest.raises(IndexError):
        second.peek()


def test_many_pushes():
    stack = Stack()
    for value in range(5_000):
        stack.push(value)
    assert [stack.pop() for _ in range(5_000)] == list(range(4_999, -1, -1))
