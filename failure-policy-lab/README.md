# SD-WAN failover and application policy

Did voice move to the approved backup path within the lab recovery budget?

## Run locally

Open Command Prompt inside this lab folder and run each line separately. Python 3 is the only dependency. On Linux or macOS use `python3` instead of `py -3`.

```bat
py -3 validate.py degraded
py -3 validate.py recovered
py -3 validate.py wrong-path
```

## Scenario and decision

Bulk traffic uses the backup early, but voice recovers eight seconds after the fault. The voice policy allows five seconds. The recovered fixture should pass every check. Exit codes are 0 for acceptance, 1 for a failed check and 2 for an input error. See [verified output](results.txt) for both runs.

### Local test results

| Scenario | Voice path after fault | Recovery time | Result |
|---|---|---|---|
| Degraded | Approved internet backup | 8s, over the 5s budget | FAIL |
| Recovered | Approved internet backup | 4s, within the 5s budget | PASS |
| Wrong path | MPLS after fault | Approved backup unobserved | [FAIL](wrong-path/result.txt) |

The degraded and recovered scenarios used the approved backup path. The degraded scenario failed
because voice traffic arrived after the recovery deadline.

## Inputs

- `policy.json` holds the expected state or acceptance criteria.
- `degraded/events.csv` and `recovered/events.csv` are synthetic observations.

## Try a variation

Change the first post-fault voice path to mpls. Compare the path verdict with the timing verdict.

## Scope

Independent offline portfolio lab with synthetic data. Events are synthetic forwarding observations from one branch and one outage. The measured interval is time to first observed matching traffic, not packet-loss duration. Results describe the lab only.
