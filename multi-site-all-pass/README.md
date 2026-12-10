# Multi-Site SD-WAN Failover Validation – All Pass

## Overview

This Python-based lab validates simulated SD-WAN voice
traffic failover across three branch locations.

## Validation Results

| Branch | Expected Path | Observed Path | Recovery Time | Budget | Status |
|---|---|---|---|---|---|
| Branch A | Internet | Internet | 4s | 5s | PASS |
| Branch B | LTE | LTE | 7s | 8s | PASS |
| Branch C | Internet | Internet | 4s | 5s | PASS |

## Test Summary

- Total branches: 3
- Passed branches: 3
- Failed branches: 0
- Validation checks: 6/6 passed
- Success rate: 100%

## Technologies Used

- Python 3
- JSON
- SD-WAN
- Automated Network Validation
- Failover and Recovery Testing

## Run Locally

```bash
py -3 validate_sites.py
```

## Expected Output

```text
Summary | 3 passed | 0 failed
```

## Project Files

- `branches.json` - Simulated branch data
- `validate_sites.py` - Automated validation script
- `results.txt` - Saved validation results

## Conclusion

All three simulated branches satisfy the expected voice
routing policies and recovery time requirements.

This lab demonstrates automated SD-WAN failover
validation using simulated network data.

[View saved validation results](results.txt)