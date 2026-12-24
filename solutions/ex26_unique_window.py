"""Worked solution for 26 · Find the longest substring without repeats."""


def longest_unique(text):
    last = {}
    left = best_start = best_length = 0
    for right, char in enumerate(text):
        if char in last:
            left = max(left, last[char] + 1)
        last[char] = right
        length = right - left + 1
        if length > best_length:
            best_start = left
            best_length = length
    return text[best_start:best_start + best_length]
