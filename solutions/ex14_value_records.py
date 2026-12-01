"""Worked solution for 14 · Identify runs by value."""

from dataclasses import dataclass


@dataclass(frozen=True)
class RunKey:
    scenario: str
    seed: int
