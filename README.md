# Python handbook

Work through 34 exercises in order. Each file gives you a task, an example and a section of the Python documentation to read when you need it. The exercises use the Python standard library. The checks use pytest.

## Start

Install [uv](https://docs.astral.sh/uv/getting-started/installation/) (`brew install uv` on macOS). Read the [first lecture](slides/ex01_function_defaults.pdf), then open [01 · Function defaults](exercises/ex01_function_defaults.py). Predict what the two calls print. From the handbook root, run

```sh
uv run python exercises/ex01_function_defaults.py
uv run pytest
```

The first run sets up Python 3.10 or newer and installs pytest. Tests run in exercise order and stop at the first failure. If the failure is in `tests/test_ex01_function_defaults.py`, edit `exercises/ex01_function_defaults.py` and rerun `uv run pytest`. Commit your exercise edits to resume on another machine.

| To | Run |
| --- | --- |
| Find the first failing check | `uv run pytest` |
| Revisit exercise 17 and see each check by name | `uv run pytest -v tests/test_ex17_bracket_stack.py` |
| See all failures in one run | `uv run pytest --maxfail=0` |

## Exercises

Each lecture works through a different example. Try its final question on paper, then open the starter. The blue header in each PDF also links to its exercise. When a starter asks you to predict an outcome, follow its “Check your prediction” link. Open the matching question in the [warm-up answers](warmups.md) to see the result and why it happens.

| Unit | Lecture | Exercise |
| --- | --- | --- |
| Working with state | [01 · Function defaults](slides/ex01_function_defaults.pdf) | [Starter](exercises/ex01_function_defaults.py) |
|  | [02 · Group events](slides/ex02_group_events.pdf) | [Starter](exercises/ex02_group_events.py) |
|  | [03 · Stream JSONL](slides/ex03_stream_jsonl.pdf) | [Starter](exercises/ex03_stream_jsonl.py) |
|  | [04 · Replay a cache](slides/ex04_cache_trace.pdf) | [Starter](exercises/ex04_cache_trace.py) |
| Sequences and functions | [05 · Slice a window](slides/ex05_slice_windows.pdf) | [Starter](exercises/ex05_slice_windows.py) |
|  | [06 · Unpack a record](slides/ex06_unpack_records.pdf) | [Starter](exercises/ex06_unpack_records.py) |
|  | [07 · Update named options](slides/ex07_keyword_options.pdf) | [Starter](exercises/ex07_keyword_options.py) |
|  | [08 · Rank tied results](slides/ex08_rank_results.pdf) | [Starter](exercises/ex08_rank_results.py) |
| Modules, files and errors | [09 · Import a command](slides/ex09_importable_cli.pdf) | [Starter](exercises/ex09_importable_cli.py) |
|  | [10 · Copy a text manifest](slides/ex10_text_files.pdf) | [Starter](exercises/ex10_text_files.py) |
|  | [11 · Trace a parse error](slides/ex11_parse_errors.pdf) | [Starter](exercises/ex11_parse_errors.py) |
|  | [12 · Manage a resource](slides/ex12_managed_resource.pdf) | [Starter](exercises/ex12_managed_resource.py) |
| Classes and iteration | [13 · Separate run histories](slides/ex13_instance_state.pdf) | [Starter](exercises/ex13_instance_state.py) |
|  | [14 · Identify records by value](slides/ex14_value_records.pdf) | [Starter](exercises/ex14_value_records.py) |
|  | [15 · Repeat a traversal](slides/ex15_repeatable_iterable.pdf) | [Starter](exercises/ex15_repeatable_iterable.py) |
|  | [16 · Merge two streams](slides/ex16_merge_streams.pdf) | [Starter](exercises/ex16_merge_streams.py) |
| Data structures and algorithms | [17 · Check nested brackets](slides/ex17_bracket_stack.pdf) | [Starter](exercises/ex17_bracket_stack.py) |
|  | [18 · Find a shortest path](slides/ex18_queue_paths.pdf) | [Starter](exercises/ex18_queue_paths.py) |
|  | [19 · Locate an insertion point](slides/ex19_lower_bound.pdf) | [Starter](exercises/ex19_lower_bound.py) |
|  | [20 · Serve jobs by priority](slides/ex20_stable_priority_queue.pdf) | [Starter](exercises/ex20_stable_priority_queue.py) |
| Standard library and reporting | [21 · Count recurring events](slides/ex21_counters.pdf) | [Starter](exercises/ex21_counters.py) |
|  | [22 · Read CSV records](slides/ex22_csv_records.pdf) | [Starter](exercises/ex22_csv_records.py) |
|  | [23 · Parse command arguments](slides/ex23_argparse.pdf) | [Starter](exercises/ex23_argparse.py) |
|  | [24 · Compare two runs](slides/ex24_run_report.pdf) | [Starter](exercises/ex24_run_report.py) |
| Data structures and algorithms II | [25 · Find a pair in sorted values](slides/ex25_pair_sum.pdf) | [Starter](exercises/ex25_pair_sum.py) |
|  | [26 · Find the longest substring without repeats](slides/ex26_unique_window.pdf) | [Starter](exercises/ex26_unique_window.py) |
|  | [27 · Reverse a linked list](slides/ex27_reverse_list.pdf) | [Starter](exercises/ex27_reverse_list.py) |
|  | [28 · Measure the depth of a binary tree](slides/ex28_tree_depth.pdf) | [Starter](exercises/ex28_tree_depth.py) |
|  | [29 · Validate a binary search tree](slides/ex29_validate_bst.pdf) | [Starter](exercises/ex29_validate_bst.py) |
|  | [30 · Count connected components](slides/ex30_components.pdf) | [Starter](exercises/ex30_components.py) |
|  | [31 · Order jobs by dependency](slides/ex31_job_order.pdf) | [Starter](exercises/ex31_job_order.py) |
|  | [32 · Build a prefix cache](slides/ex32_prefix_cache.pdf) | [Starter](exercises/ex32_prefix_cache.py) |
|  | [33 · Generate compatible configurations](slides/ex33_configurations.pdf) | [Starter](exercises/ex33_configurations.py) |
|  | [34 · Find the minimum path cost](slides/ex34_minimum_path.pdf) | [Starter](exercises/ex34_minimum_path.py) |

Open the worked solution after your attempt. [Python tutorial](https://docs.python.org/3/tutorial/) · [Solutions](solutions/)

## Extras

Use the [interpreter reference](extras/interpreter.md) for the REPL, `python -m` and interpreter paths. Read [Python environments and package locations](slides/extra_environment.pdf), then try the [environment setup lab](extras/virtual-environments.md) to verify which Python sees an installed package.

The [lecture sources](slides/source/) are editable. Rebuild the PDFs with `uv run slides/build.py`.
