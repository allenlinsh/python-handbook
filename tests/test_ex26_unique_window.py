from exercises.ex26_unique_window import longest_unique


def test_empty_and_repeated():
    assert longest_unique("") == ""
    assert longest_unique("zzzz") == "z"


def test_contiguous_and_earliest():
    assert longest_unique("pwwkew") == "wke"
    assert longest_unique("abcabc") == "abc"


def test_an_old_repeat_cannot_move_the_start_back():
    assert longest_unique("abba") == "ab"
    assert longest_unique("tmmzuxt") == "mzuxt"


def test_spaces_case_and_unicode():
    assert longest_unique("a Aπa") == "a Aπ"


def test_longest_window_ends_at_last_character():
    assert longest_unique("aaabcdef") == "abcdef"
