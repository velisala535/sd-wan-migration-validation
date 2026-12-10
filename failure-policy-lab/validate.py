"""SD-WAN failover and application policy. Run against a local snapshot folder."""
import argparse
import json
import sys
from pathlib import Path
import csv
from math import isfinite

ROOT = Path(__file__).resolve().parent


def evaluate(snapshot):
    policy = json.loads((ROOT / "policy.json").read_text())
    with (snapshot / "events.csv").open(newline="") as stream:
        rows = list(csv.DictReader(stream))
    times = [float(row["seconds"]) for row in rows]
    if not all(isfinite(t) and t >= 0 for t in times) or times != sorted(times):
        raise ValueError("Expected finite nonnegative timestamps in order")
    faults = [i for i, row in enumerate(rows) if row["event"] == "primary_down" and row["path"] == policy["primary"]]
    if len(faults) != 1:
        raise ValueError("Expected one primary-path outage")
    fault = faults[0]
    app = policy["application"]
    traffic = [i for i, row in enumerate(rows) if row["event"] == "forward" and row["application"] == app]
    before = [i for i in traffic if i < fault]
    after = [i for i in traffic if i > fault]
    primary = rows[before[-1]]["path"] if before else "unobserved"
    first = rows[after[0]]["path"] if after else "unobserved"
    backup = [i for i in after if rows[i]["path"] == policy["backup"]]
    delay = times[backup[0]] - times[fault] if backup else None
    yield app, "Pre-fault path", primary == policy["primary"], primary
    yield app, "First post-fault path", first == policy["backup"], first
    limit = policy["max_recovery_seconds"]
    detail = "backup unobserved" if delay is None else f"{delay:g}s observed; budget {limit}s"
    yield app, "Recovery budget", delay is not None and delay <= limit, detail


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("snapshot", type=Path, help="Directory containing the observed data")
    args = parser.parse_args()
    try:
        checks = list(evaluate(args.snapshot))
        if not checks:
            raise ValueError("No checks produced")
    except (ValueError, OSError, KeyError, TypeError) as error:
        print(f"Input error: {error}", file=sys.stderr)
        return 2
    for subject, check, passed, detail in checks:
        status = "PASS" if passed else "FAIL"
        print(f"{status} | {subject} | {check} | {detail}")
    return 0 if all(passed for _, _, passed, _ in checks) else 1


if __name__ == "__main__":
    sys.exit(main())
