"""17 · Check nested brackets

Every closing bracket must match the most recent unmatched opening bracket.
Use a stack to check (), [] and {}. Ignore other characters. An empty string
is balanced. Quotes have no special meaning.

    balanced("run([a], {b})") == True

Predict what happens with "([)]". Aim for O(n) time and O(d) space for
a string of length n with maximum nesting depth d.

At ) it fails because there is an unmatched [ opening.
O(n) time for scanning each character, and O(d) space for storing d unmatched openings.

Check your prediction:
https://github.com/allenlinsh/python-handbook/blob/main/warmups.md#exercise-17

Reading: https://docs.python.org/3/tutorial/datastructures.html#using-lists-as-stacks
"""


def is_opening(a) -> bool:
    return a == "(" or a == "[" or a == "{"


def is_closing(a) -> bool:
    return a == ")" or a == "]" or a == "}"


def has_match(a, b) -> bool:
    return a is not None and (
        (a == "(" and b == ")") or (a == "[" and b == "]") or (a == "{" and b == "}")
    )


def is_wrong_match(a, b) -> bool:
    return a is not None and (
        (a == "(" and b != ")") or (a == "[" and b != "]") or (a == "{" and b != "}")
    )


def balanced(text):
    unmatched_openings = []
    for c in text:
        try:
            current_unmatched = unmatched_openings[-1]
        except:
            current_unmatched = None

        if has_match(current_unmatched, c):
            unmatched_openings.pop()
        else:
            # wrong match
            if is_closing(c):
                if current_unmatched is None or is_wrong_match(current_unmatched, c):
                    return False
            # no match yet
            if is_opening(c):
                unmatched_openings.append(c)
    if len(unmatched_openings) == 0:
        return True
    else:
        return False


def balanced_alt(text):
    matches = {")": "(", "]": "[", "}": "{"}
    openings = []
    for char in text:
        if char in "([{":
            openings.append(char)
        elif char in matches:  # if they're closing characters
            if not openings or openings.pop() != matches[char]:
                return False
    return not openings
