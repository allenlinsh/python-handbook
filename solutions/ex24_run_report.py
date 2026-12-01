"""Worked solution for 24 · Compare two runs."""

import json


def render_report(case_ids, path):
    roster = list(case_ids)
    assigned = set(roster)
    if len(assigned) != len(roster):
        raise ValueError("duplicate assigned case")

    outcomes = {"before": {}, "after": {}}
    with open(path, encoding="utf-8") as source:
        records = json.load(source)
    for record in records:
        case, arm, won = record["case"], record["arm"], record["won"]
        if case not in assigned or arm not in outcomes or type(won) is not bool:
            raise ValueError(f"invalid outcome for {case!r} in {arm!r}")
        if case in outcomes[arm]:
            raise ValueError(f"duplicate outcome for {case!r} in {arm!r}")
        outcomes[arm][case] = won

    before, after = outcomes["before"], outcomes["after"]
    paired = before.keys() & after.keys()
    report = {
        "assigned": len(assigned),
        "paired": len(paired),
        "gained": sum(not before[case] and after[case] for case in paired),
        "lost": sum(before[case] and not after[case] for case in paired),
        "missing_before": sorted(assigned - before.keys()),
        "missing_after": sorted(assigned - after.keys()),
    }
    return json.dumps(report, sort_keys=True, separators=(",", ":")) + "\n"
