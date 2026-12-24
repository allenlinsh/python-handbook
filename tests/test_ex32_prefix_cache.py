from exercises.ex32_prefix_cache import PrefixCache


def test_only_complete_keys_match():
    cache = PrefixCache()
    cache.put("runner", 9)
    assert cache.longest("run") is None
    assert cache.longest("runners") == 9
    assert cache.longest("Runner") is None


def test_fall_back_to_last_stored_prefix():
    cache = PrefixCache()
    cache.put("run", 4)
    cache.put("runner", 9)
    assert cache.longest("running") == 4
    assert cache.longest("runner") == 9


def test_branching_and_overwrite():
    cache = PrefixCache()
    cache.put("ab", 2)
    cache.put("ac", 3)
    cache.put("ab", 0)
    assert cache.longest("abc") == 0
    assert cache.longest("ac") == 3


def test_empty_prefix_and_separate_instances():
    cache = PrefixCache()
    assert cache.longest("") is None
    cache.put("", 8)
    cache.put("a", 0)
    assert cache.longest("") == cache.longest("b") == 8
    assert cache.longest("a") == 0
    assert PrefixCache().longest("a") is None


def test_long_key():
    cache = PrefixCache()
    key = "x" * 2000
    cache.put(key, -1)
    assert cache.longest(key + "y") == -1
