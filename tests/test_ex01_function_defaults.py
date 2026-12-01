from exercises.ex01_function_defaults import collect_batch


def test_calls_without_buffer_keep_their_own_events():
    first = collect_batch(["open"])
    second = collect_batch(["close"])
    assert first == ["open"], "The second call changed the first result."
    assert second == ["close"], "The new batch inherited an earlier event."


def test_empty_batches_are_independent():
    first = collect_batch([])
    second = collect_batch([])
    assert first == []
    assert second == []
    assert first is not second, "Two omitted buffers must produce different lists."


def test_empty_supplied_buffer_is_used_in_place():
    buffer = []
    result = collect_batch(["a", "b"], buffer)
    assert result is buffer, "A supplied empty list is still the caller's buffer."
    assert buffer == ["a", "b"]


def test_append_preserves_previous_items_order_and_duplicates():
    buffer = ["prior"]
    result = collect_batch(iter(["b", "a", "b"]), buffer)
    assert result is buffer
    assert result == ["prior", "b", "a", "b"]
