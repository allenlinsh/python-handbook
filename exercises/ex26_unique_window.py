"""26 · Find the longest substring without repeats

Return the longest contiguous part of text in which every character occurs
once. Break ties by earliest start. Compare characters exactly, including
spaces and case. Return an empty string for empty input.

    longest_unique("pwwkew") == "wke"

Predict the result for "abba". Use a sliding window. Aim for O(n) time
and O(k) extra space for k distinct characters, excluding the result.

Check your prediction:
https://github.com/allenlinsh/python-handbook/blob/main/warmups.md#exercise-26

Reading: https://docs.python.org/3/library/stdtypes.html#mapping-types-dict
"""


def longest_unique(text):
    raise NotImplementedError("Return the earliest longest substring with distinct characters.")
