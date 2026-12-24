from exercises.ex27_reverse_list import Node, reverse_list


def test_empty_and_single():
    assert reverse_list(None) is None
    node = Node(4)
    assert reverse_list(node) is node
    assert node.next is None


def test_reverse_links_between_the_original_nodes():
    third = Node(8)
    second = Node(3, third)
    first = Node(8, second)
    assert reverse_list(first) is third
    assert third.next is second
    assert second.next is first
    assert first.next is None
    assert [first.value, second.value, third.value] == [8, 3, 8]


def test_reversing_twice_restores_head():
    tail = Node(2)
    head = Node(1, tail)
    assert reverse_list(reverse_list(head)) is head
    assert head.next is tail
    assert tail.next is None


def test_long_chain():
    head = None
    for value in range(2000):
        head = Node(value, head)
    current = reverse_list(head)
    for value in range(2000):
        assert current.value == value
        current = current.next
    assert current is None
