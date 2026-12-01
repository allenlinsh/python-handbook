import pytest

from exercises.ex07_keyword_options import update_options


def test_omitted_keys_keep_their_previous_state():
    original = {"limit": 2, "seed": 9}
    result = update_options(original)
    assert result == original, "An omitted label must stay absent."
    assert result is not original, "Return a new dictionary, even with no changes."


def test_setting_none_clears_only_that_option():
    original = {"label": "dev", "limit": 3, "seed": 6}
    assert update_options(original, limit=None) == {"label": "dev", "limit": None, "seed": 6}
    assert update_options(original, label=None) == {"label": None, "limit": 3, "seed": 6}
    assert original == {"label": "dev", "limit": 3, "seed": 6}


def test_falsy_values_and_new_keys():
    assert update_options({}, limit=0, label="") == {"label": "", "limit": 0}
    assert update_options({}, label=None) == {"label": None}


@pytest.mark.parametrize("args", [({}, "test"), ({}, "test", 4)])
def test_options_require_keywords(args):
    with pytest.raises(TypeError):
        update_options(*args)
