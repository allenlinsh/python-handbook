"""Worked solution for 17 · Check nested brackets."""


def balanced(text):
    matches = {")": "(", "]": "[", "}": "{"}
    opening = []
    for char in text:
        if char in "([{":
            opening.append(char)
        elif char in matches:
            if not opening or opening.pop() != matches[char]:
                return False
    return not opening
