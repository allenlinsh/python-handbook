"""32 · Build a prefix cache

Store string keys with integer values in a trie. put(key, value) inserts or
replaces an entry. longest(text) returns the value for the longest stored
key that matches the start of text, or None when none matches. Keys are
case-sensitive. An empty key matches every string.

    cache = PrefixCache()
    cache.put("run", 4)
    cache.put("runner", 9)
    assert cache.longest("runners") == 9

Predict the result for "running". Follow one link per character. Aim for
O(m) average time for an input of length m, even when the cache is large.

Check your prediction:
https://github.com/allenlinsh/python-handbook/blob/main/warmups.md#exercise-32

Reading: https://docs.python.org/3/library/stdtypes.html#dict.setdefault
"""


class PrefixCache:
    def __init__(self):
        pass

    def put(self, key, value):
        raise NotImplementedError("Store a value at the end of the key.")

    def longest(self, text):
        raise NotImplementedError("Find the longest stored prefix of text.")
