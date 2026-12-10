\# Multi-site SD-WAN failover validation



This Python lab evaluates simulated voice failover across three branches in one run.

Each branch has its own approved backup transport and recovery budget.



| Branch | First voice path after the fault | Time to approved backup |

|---|---|---|

| `branch-a` | PASS · Internet | PASS · 4s within a 5s budget |

| `branch-b` | PASS · LTE | FAIL · 9s against an 8s budget |

| `branch-c` | FAIL · MPLS observed, internet expected | PASS · 5s meets the 5s budget |



\## Run locally



From this folder, run:



```bat

py -3 validate\_sites.py

```



The sample intentionally produces one passing branch and two failing branches.

The script exits with code `1` if any branch fails a check and `0` if all pass.



\[View the saved output](results.txt)

