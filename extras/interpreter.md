# Using the Python interpreter

Run these examples from the handbook root on macOS or Linux.

| Command | What it does |
| --- | --- |
| `python3` | Starts an interactive Python session. At the `>>>` prompt, enter `sum([2, 3])`. Enter `exit()` to return to your shell. |
| `uv run python exercises/ex01_function_defaults.py` | Runs exercise 01 by file path using the handbook's Python. |
| `uv run python -m exercises.ex01_function_defaults` | Runs the same exercise by module name. Use dots between names and omit `.py`. |

To see which Python your shell selected, run:

```sh
python3 -c 'import sys; print(sys.executable)'
```

Repeat this command after activating a virtual environment. The path should now point inside that environment.

[Python tutorial, chapter 2](https://docs.python.org/3/tutorial/interpreter.html) · [Python command-line options](https://docs.python.org/3/using/cmdline.html#cmdoption-m)
