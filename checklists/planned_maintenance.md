# Planned Maintenance — Go / No-Go Checklist

> Run T-24h before any planned maintenance window. Any "No" → halt; escalate.

## Window & approvals
- [ ] Change record approved (CAB / equivalent)
- [ ] Customer / stakeholders notified
- [ ] Maintenance window confirmed; out-of-hours coverage in place

## Redundancy verification
- [ ] N+1 path active and verified healthy (UPS, generator, cooling, network)
- [ ] No suppressed alarms on redundant gear
- [ ] Failover tested or recently verified

## Resources
- [ ] Lead engineer + backup identified
- [ ] Vendor support on standby (if applicable)
- [ ] All required spares on site
- [ ] All tools available and calibrated

## Safety
- [ ] PPE confirmed; permits issued
- [ ] LOTO procedures reviewed; tags ready
- [ ] Fire watch arrangements (if hot work)

## Rollback
- [ ] Rollback procedure documented and reviewed
- [ ] Rollback time budget calculated and accepted
- [ ] Stop-conditions defined (what aborts the change)

## Final go / no-go

- [ ] **GO** — all items above are "Yes"
- [ ] **NO-GO** — at least one "No"; window postponed
