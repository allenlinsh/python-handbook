"""17 · Check nested brackets

Every closing bracket must match the most recent unmatched opening bracket.
Use a stack to check (), [] and {}. Ignore other characters. An empty string
is balanced. Quotes have no special meaning.

    balanced("run([a], {b})") == True

Predict what happens with "([)]". Aim for O(n) time and O(d) space for
a string of length n with maximum nesting depth d.

Check your prediction:
https://github.com/allenlinsh/python-handbook/blob/main/warmups.md#exercise-17

Reading: https://docs.python.org/3/tutorial/datastructures.html#using-lists-as-stacks
"""


def balanced(text):
    raise NotImplementedError("Check that every bracket closes in order.")
