# Python handbook

Work through four Python exercises in order. Each one has an editable file, tests and a reading from the official Python tutorial. You need Python 3.10 or newer. The exercises use the standard library.

## Start

Open [01 · Function defaults](exercises/ex01_function_defaults.py). Read the example and predict its output before running anything. From the repository root, run:

```sh
python3 practice.py
```

Edit the exercise and rerun the same command. It stops at the first failing check and prints the file to work on. When your code passes, it checks the next exercise. Your files are your progress. Commit them when you want to resume on another machine.

| Exercise | Completion check | Reading |
| --- | --- | --- |
| [01 · Function defaults](exercises/ex01_function_defaults.py) | Separate calls get independent buffers. A caller can also supply a buffer. | [Default argument values](https://docs.python.org/3/tutorial/controlflow.html#default-argument-values) |
| [02 · Group events](exercises/ex02_group_events.py) | Group events by workspace and handle repeated IDs without changing their order. | [Dictionaries](https://docs.python.org/3/tutorial/datastructures.html#dictionaries) and [sets](https://docs.python.org/3/tutorial/datastructures.html#sets) |
| [03 · Stream JSONL](exercises/ex03_stream_jsonl.py) | Read one line at a time, yield the final short batch and locate a malformed line. | [Iterators and generators](https://docs.python.org/3/tutorial/classes.html#iterators) |
| [04 · Replay a cache trace](exercises/ex04_cache_trace.py) | Predict which entry is evicted after repeated reads and overwrites. | [Looping through dictionaries](https://docs.python.org/3/tutorial/datastructures.html#looping-techniques) |

Use `python3 practice.py 3` to revisit a single exercise or `python3 -m unittest discover -v` to run every test. Compare with the [worked solutions](solutions/) after your attempt. On a later pass, try exercise 04 from its tests with your previous implementation closed.
