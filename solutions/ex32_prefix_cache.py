"""Worked solution for 32 · Build a prefix cache."""


class Node:
    def __init__(self):
        self.children = {}
        self.value = None


class PrefixCache:
    def __init__(self):
        self.root = Node()

    def put(self, key, value):
        node = self.root
        for char in key:
            if char not in node.children:
                node.children[char] = Node()
            node = node.children[char]
        node.value = value

    def longest(self, text):
        node = self.root
        best = node.value
        for char in text:
            if char not in node.children:
                break
            node = node.children[char]
            if node.value is not None:
                best = node.value
        return best
