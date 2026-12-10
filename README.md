# MPLS to Cisco SD-WAN Migration Validation

![Python](https://img.shields.io/badge/Python-3-blue)
![SD-WAN](https://img.shields.io/badge/Networking-SD--WAN-orange)
![Validation](https://img.shields.io/badge/Validation-6%2F6_Passed-brightgreen)
![Environment](https://img.shields.io/badge/Environment-Simulation-lightgrey)

## Project Overview

A network automation and validation portfolio project
focused on MPLS to Cisco Viptela SD-WAN migration,
application-aware routing, WAN failover, and recovery
time compliance.

The project includes a 15-branch migration case study
and independent Python-based validation labs using
synthetic network observations.

## Key Objectives

- Automate SD-WAN failover validation.
- Validate application-aware routing policies.
- Verify primary and backup WAN path selection.
- Detect incorrect traffic forwarding.
- Evaluate recovery time against defined budgets.
- Generate automated PASS/FAIL validation reports.

## Technologies and Concepts

- Python 3
- JSON and CSV
- Cisco Viptela SD-WAN
- MPLS, Internet and LTE
- Application-Aware Routing
- Network Automation
- Failover and Recovery Validation
- Git and GitHub

## Hands-On Validation Labs

| Lab | Description | Results |
|---|---|---|
| [Failure Policy Lab](failure-policy-lab/) | Single-branch failover and policy validation | Pass and fail scenarios |
| [Multi-Site Failover Lab](multi-site-failover-lab/) | Detection of routing and recovery violations | 1 passed, 2 failed |
| [Multi-Site All Pass](multi-site-all-pass/) | Validation of compliant branch configurations | 3 passed, 0 failed |

## Network Architecture

```text
             SD-WAN Environment
                     |
       +-------------+-------------+
       |             |             |
    Branch A     Branch B      Branch C
       |             |             |
    Internet        LTE         Internet
       |             |             |
       +-------------+-------------+
                     |
         Python Validation Engine
                     |
            PASS / FAIL Report
```

## Multi-Site Validation Results

### Failure Scenario

| Branch | Voice Path | Recovery | Result |
|---|---|---|---|
| Branch A | Internet | 4s / 5s | PASS |
| Branch B | LTE | 9s / 8s | FAIL |
| Branch C | MPLS (incorrect) | 5s / 5s | FAIL |

The validation engine successfully identifies recovery
budget violations and incorrect voice traffic paths.

### Successful Scenario

| Branch | Expected Path | Observed Path | Recovery | Budget | Result |
|---|---|---|---|---|---|
| Branch A | Internet | Internet | 4s | 5s | PASS |
| Branch B | LTE | LTE | 7s | 8s | PASS |
| Branch C | Internet | Internet | 4s | 5s | PASS |

### Final Test Summary

- Total branches: 3
- Passed branches: 3
- Failed branches: 0
- Validation checks: 6/6 passed
- Successful scenario pass rate: 100%

[View failure scenario results](multi-site-failover-lab/results.txt)

[View successful scenario results](multi-site-all-pass/results.txt)

## Repository Structure

```text
sd-wan-migration-validation/
|
|-- .github/workflows/
|-- failure-policy-lab/
|-- multi-site-failover-lab/
|-- multi-site-all-pass/
|   |-- branches.json
|   |-- validate_sites.py
|   |-- results.txt
|   |-- README.md
|-- README.md
```

## How to Run

Clone the repository:

```bash
git clone https://github.com/velisala535/sd-wan-migration-validation.git
```

Navigate to the successful validation lab:

```bash
cd sd-wan-migration-validation/multi-site-all-pass
```

Execute on Windows:

```bash
py -3 validate_sites.py
```

Execute on Linux or macOS:

```bash
python3 validate_sites.py
```

Expected output:

```text
Summary | 3 passed | 0 failed
```

## Engineering Skills Demonstrated

- Network policy validation
- Python-based network automation
- Multi-site configuration validation
- WAN path selection and troubleshooting
- Recovery budget compliance testing
- Positive and negative scenario testing
- Technical documentation and reporting

## Scope and Limitations

The executable labs use synthetic network data in
an offline simulation environment. Recovery times
are simulated observations, not measurements from
live production network devices.

## Author

Jayanth Velisala

Network Infrastructure | Network Automation | SD-WAN

- [LinkedIn](https://www.linkedin.com/in/jayanth-velisala)
- [GitHub](https://github.com/velisala535)
