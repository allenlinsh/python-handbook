"""Smoke tests for the optional environment lab."""

from importlib.metadata import distribution
from pathlib import Path
import sys


def test_interpreter_uses_a_virtual_environment():
    assert sys.prefix != sys.base_prefix, "Activate the lab's virtual environment."


def test_pinned_dependency_is_installed_inside_this_environment():
    requirement = Path(__file__).with_name("requirements.txt").read_text().strip()
    name, version = requirement.split("==")
    installed = distribution(name)
    assert installed.version == version
    package_dir = Path(installed.locate_file("")).resolve()
    assert package_dir.is_relative_to(Path(sys.prefix).resolve()), str(package_dir)
