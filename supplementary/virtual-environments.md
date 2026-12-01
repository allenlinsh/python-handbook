# Reproduce a Python environment

Set up a second copy of the handbook and prove which interpreter and package it uses. The 24 exercises use the standard library. This lab adds one dependency, `wheel`, so you can practice installing a pinned version.

## Start from a clean checkout

From the root of your existing handbook on macOS or Linux, clone it into a new temporary directory. This uses the committed files and leaves your exercise edits in your working copy.

```sh
lab_dir=$(mktemp -d)
git clone --quiet . "$lab_dir/handbook"
cd "$lab_dir/handbook"
python3 -m venv .venv
source .venv/bin/activate
```

## Install and verify

Predict what directory the first command will print. Then install the version in the lab's requirements file and run its setup tests.

```sh
python -c 'import sys; print(sys.executable)'
python -m pip install -r supplementary/requirements.txt
python -m wheel version
python -m unittest -v supplementary.check_environment
```

You should see the interpreter inside `.venv/bin`, wheel version 0.45.1 and two passing tests. The tests check both the installed version and its location. To compare with your regular shell:

```sh
deactivate
python3 -c 'import sys; print(sys.executable)'
```

If a script reports a missing dependency, compare its interpreter path with the path printed by `python -m pip --version`. Both should refer to the environment you intended to use.

[Python tutorial, chapter 12](https://docs.python.org/3/tutorial/venv.html)
