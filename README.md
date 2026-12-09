# sd-wan-migration-validation
Validation case study for a 15-branch Cisco Viptela SD-WAN migration, covering routing policies, failover, and WAN performance.
# MPLS to Cisco SD-WAN Migration Validation

At DXC Technology, I led network validation for an enterprise migration from MPLS to Cisco Viptela SD-WAN across 15 branch sites. I designed more than 150 test cases to check how the network handled branch traffic during turn-up.

## Validation scope

| Area | What the tests checked |
|---|---|
| Traffic policy | Did each class of traffic follow its configured policy? |
| Application-aware routing | Did application traffic use the intended WAN path? |
| Failover | When the primary path became unavailable, did traffic switch to the backup path as expected? |
| WAN performance | How did branch performance compare with its baseline? |
