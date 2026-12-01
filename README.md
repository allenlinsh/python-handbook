# Python handbook

Work through 24 exercises in order. Each file gives you a task, an example and a section of the Python documentation to read when you need it. The exercises and checks run on Python 3.10 or newer using the standard library.

## Start

Open [01 · Function defaults](exercises/ex01_function_defaults.py). Predict what its two calls will print, then run:

```sh
python3 exercises/ex01_function_defaults.py
python3 practice.py
```

Fix the behavior and rerun `python3 practice.py`. It checks completed exercises and stops at the first unfinished one. Your edited files are your progress. Commit them to resume on another machine.

## Exercises

| Unit | Exercises in order | What you practice |
| --- | --- | --- |
| 01–04 · Working with state | [01 Defaults](exercises/ex01_function_defaults.py), [02 Group events](exercises/ex02_group_events.py), [03 Stream JSONL](exercises/ex03_stream_jsonl.py), [04 Replay a cache](exercises/ex04_cache_trace.py) | Trace what persists across calls, process a file one batch at a time, and predict a cache eviction. |
| 05–08 · Sequences and functions | [05 Slice windows](exercises/ex05_slice_windows.py), [06 Unpack records](exercises/ex06_unpack_records.py), [07 Keyword options](exercises/ex07_keyword_options.py), [08 Rank results](exercises/ex08_rank_results.py) | Handle sequence boundaries, distinguish an omitted argument from an explicit value, and preserve order when sort keys tie. |
| 09–12 · Modules, files and errors | [09 Importable CLI](exercises/ex09_importable_cli.py), [10 Text files](exercises/ex10_text_files.py), [11 Parse errors](exercises/ex11_parse_errors.py), [12 Managed resource](exercises/ex12_managed_resource.py) | Run code as a module or a script, explain a bad input, and release a resource even when processing fails. |
| 13–16 · Classes and iteration | [13 Instance state](exercises/ex13_instance_state.py), [14 Value records](exercises/ex14_value_records.py), [15 Repeatable iterable](exercises/ex15_repeatable_iterable.py), [16 Merge streams](exercises/ex16_merge_streams.py) | Keep instances independent, use records as dictionary keys, and merge sorted streams without reading them into memory. |
| 17–20 · Data structures and algorithms | [17 Bracket stack](exercises/ex17_bracket_stack.py), [18 Shortest path](exercises/ex18_queue_paths.py), [19 Binary search](exercises/ex19_lower_bound.py), [20 Priority queue](exercises/ex20_stable_priority_queue.py) | Match nested brackets, find a path in a graph, locate a boundary among duplicates, and keep equal-priority jobs in arrival order. |
| 21–24 · Standard library and reporting | [21 Counters](exercises/ex21_counters.py), [22 CSV records](exercises/ex22_csv_records.py), [23 Argument parsing](exercises/ex23_argparse.py), [24 Run report](exercises/ex24_run_report.py) | Count observations, read quoted fields, validate command-line options, and report outcomes from paired runs. |

Use `python3 practice.py --list` for file paths, `python3 practice.py 17` to revisit one exercise, or `python3 -m unittest discover -v` to run all the checks. Open the worked solution after your attempt. [Python tutorial](https://docs.python.org/3/tutorial/) · [Solutions](solutions/)

## Supplementary

Use the [interpreter reference](supplementary/interpreter.md) for the REPL, `python -m` and interpreter paths. Try the [environment setup lab](supplementary/virtual-environments.md) to install a pinned dependency from a clean checkout and verify which Python sees it.
