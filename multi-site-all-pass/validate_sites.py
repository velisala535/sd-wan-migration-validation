import json
from pathlib import Path

data_file = Path(__file__).with_name("branches.json")
branches = json.loads(data_file.read_text(encoding="utf-8-sig"))
passed_sites = 0

for branch in branches:
    site = branch["site"]
    approved = branch["approved_backup"]
    observed = branch["first_voice_path"]
    budget = branch["budget_seconds"]
    recovery = branch["seconds_to_approved_backup"]

    path_ok = observed == approved
    recovery_ok = recovery is not None and recovery <= budget
    recovery_detail = f"{recovery}s" if recovery is not None else "backup unobserved"

    print(f"{site} | {'PASS' if path_ok else 'FAIL'} | "
          f"First voice path | expected {approved}, observed {observed}")
    print(f"{site} | {'PASS' if recovery_ok else 'FAIL'} | "
          f"Recovery budget | limit {budget}s, observed {recovery_detail}")

    if path_ok and recovery_ok:
        passed_sites += 1

failed_sites = len(branches) - passed_sites
print(f"\nSummary | {passed_sites} passed | {failed_sites} failed")
raise SystemExit(1 if failed_sites else 0)