"""Spec: first-in, first-out queue stored in a fixed-size circular array.

Module: ds.ring_buffer_queue
Class: RingBufferQueue, created empty with a capacity. Raises ValueError if
the capacity is less than 1. O(capacity).

Capacity changes only when the caller calls resize. Every slot is usable.

- enqueue: add a value at the back. Raises OverflowError if the queue is
  full, leaving it unchanged. O(1).
- dequeue: remove and return the front value. Raises IndexError if the queue
  is empty. O(1).
- peek: return the front value without removing it. Raises IndexError if the
  queue is empty. O(1).
- is_empty: return True if the queue holds no values, else False. O(1).
- is_full: return True if the queue is at capacity, else False. O(1).
- resize: grow to a new capacity, keeping the values in order. Raises
  ValueError, leaving the queue unchanged, if the new capacity isn't greater
  than the current one. O(new capacity).

Any value can be stored, including None.
"""

import pytest

from ds.ring_buffer_queue import RingBufferQueue


def fill(queue, values):
    for value in values:
        queue.enqueue(value)


def drain(queue):
    values = []
    while not queue.is_empty():
        assert len(values) < 100, "queue never became empty"
        values.append(queue.dequeue())
    return values


def wrapped_queue():
    """Return a full queue of capacity 4 holding 3, 4, 5, 6 after a wrap."""
    queue = RingBufferQueue(4)
    fill(queue, [1, 2, 3, 4])
    assert queue.dequeue() == 1
    assert queue.dequeue() == 2
    fill(queue, [5, 6])
    return queue


@pytest.mark.parametrize("capacity", [0, -1])
def test_capacity_below_one_raises(capacity):
    with pytest.raises(ValueError):
        RingBufferQueue(capacity)


def test_new_queue_is_empty_not_full():
    queue = RingBufferQueue(2)
    assert queue.is_empty() is True
    assert queue.is_full() is False


@pytest.mark.parametrize("operation", ["dequeue", "peek"])
def test_empty_queue_raises(operation):
    with pytest.raises(IndexError):
        getattr(RingBufferQueue(2), operation)()


def test_single_element():
    queue = RingBufferQueue(3)
    queue.enqueue(1)
    assert queue.is_empty() is False
    assert queue.is_full() is False
    assert queue.peek() == 1
    assert queue.dequeue() == 1
    assert queue.is_empty() is True


def test_capacity_one_is_reusable():
    queue = RingBufferQueue(1)
    for value in [1, 2, 3]:
        queue.enqueue(value)
        assert queue.is_full() is True
        assert queue.is_empty() is False
        assert queue.dequeue() == value
        assert queue.is_empty() is True
        assert queue.is_full() is False


def test_dequeue_returns_first_in_first_out():
    queue = RingBufferQueue(3)
    fill(queue, [1, 2, 3])
    assert drain(queue) == [1, 2, 3]


def test_peek_does_not_remove():
    queue = RingBufferQueue(2)
    fill(queue, [1, 2])
    assert queue.peek() == 1
    assert queue.peek() == 1
    assert queue.dequeue() == 1
    assert queue.peek() == 2


def test_all_slots_are_usable():
    queue = RingBufferQueue(3)
    fill(queue, [1, 2])
    assert queue.is_full() is False
    queue.enqueue(3)
    assert queue.is_full() is True


def test_enqueue_when_full_raises_and_changes_nothing():
    queue = RingBufferQueue(2)
    fill(queue, [1, 2])
    with pytest.raises(OverflowError):
        queue.enqueue(3)
    assert queue.is_full() is True
    assert drain(queue) == [1, 2]


def test_usable_after_failed_dequeue():
    queue = RingBufferQueue(2)
    with pytest.raises(IndexError):
        queue.dequeue()
    fill(queue, [1, 2])
    assert drain(queue) == [1, 2]


def test_wraparound_keeps_order():
    queue = wrapped_queue()
    assert queue.is_full() is True
    assert queue.peek() == 3
    assert drain(queue) == [3, 4, 5, 6]


def test_enqueue_when_full_and_wrapped_changes_nothing():
    queue = wrapped_queue()
    with pytest.raises(OverflowError):
        queue.enqueue(7)
    assert drain(queue) == [3, 4, 5, 6]


def test_many_wraps():
    queue = RingBufferQueue(3)
    fill(queue, [0, 1])
    for value in range(2, 50):
        queue.enqueue(value)
        assert queue.is_full() is True
        assert queue.dequeue() == value - 2
        assert queue.is_full() is False
    assert drain(queue) == [48, 49]


@pytest.mark.parametrize("value", [None, 0, "", False])
def test_falsy_values(value):
    queue = RingBufferQueue(1)
    queue.enqueue(value)
    assert queue.is_empty() is False
    assert queue.peek() is value
    assert queue.dequeue() is value
    assert queue.is_empty() is True


def test_resize_empty_queue():
    queue = RingBufferQueue(1)
    queue.resize(3)
    assert queue.is_empty() is True
    fill(queue, [1, 2, 3])
    assert queue.is_full() is True
    assert drain(queue) == [1, 2, 3]


def test_resize_single_element():
    queue = RingBufferQueue(1)
    queue.enqueue(1)
    queue.resize(2)
    assert queue.is_full() is False
    queue.enqueue(2)
    assert queue.is_full() is True
    assert drain(queue) == [1, 2]


def test_resize_full_queue_then_fill_new_space():
    queue = RingBufferQueue(2)
    fill(queue, [1, 2])
    queue.resize(4)
    assert queue.is_full() is False
    fill(queue, [3, 4])
    assert queue.is_full() is True
    with pytest.raises(OverflowError):
        queue.enqueue(5)
    assert drain(queue) == [1, 2, 3, 4]


def test_resize_wrapped_queue_then_fill_new_space():
    queue = wrapped_queue()
    queue.resize(6)
    assert queue.is_full() is False
    assert queue.peek() == 3
    fill(queue, [7, 8])
    assert queue.is_full() is True
    assert drain(queue) == [3, 4, 5, 6, 7, 8]


def test_resize_partly_filled_wrapped_queue():
    queue = wrapped_queue()
    assert queue.dequeue() == 3
    queue.resize(5)
    fill(queue, [7, 8])
    assert queue.is_full() is True
    assert drain(queue) == [4, 5, 6, 7, 8]


def test_wraparound_after_resize():
    queue = wrapped_queue()
    queue.resize(5)
    queue.enqueue(7)
    assert queue.dequeue() == 3
    assert queue.dequeue() == 4
    fill(queue, [8, 9])
    assert queue.is_full() is True
    assert drain(queue) == [5, 6, 7, 8, 9]


@pytest.mark.parametrize("new_capacity", [-1, 0, 3, 4])
def test_resize_that_does_not_grow_raises_and_changes_nothing(new_capacity):
    queue = wrapped_queue()
    with pytest.raises(ValueError):
        queue.resize(new_capacity)
    assert queue.is_full() is True
    assert drain(queue) == [3, 4, 5, 6]
