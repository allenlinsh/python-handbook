"""27 · Reverse a linked list

Each Node holds a value and a link named next. The last node points to
None. Given the first node of a finite chain with no cycle, reverse the
links in place and return the new first node. Keep every node and its
value. An empty list has head None.

    tail = Node(7)
    head = Node(3, tail)
    assert reverse_list(head) is tail

Predict what head.next and tail.next refer to after this call. Use a loop
with O(n) time and O(1) extra space.

Check your prediction:
https://github.com/allenlinsh/python-handbook/blob/main/warmups.md#exercise-27

Reading: https://docs.python.org/3/reference/simple_stmts.html#assignment-statements
"""


class Node:
    def __init__(self, value, next_node=None):
        self.value = value
        self.next = next_node


def reverse_list(head):
    raise NotImplementedError("Reverse the links and return the new head.")
