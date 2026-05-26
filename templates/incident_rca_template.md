# Incident RCA — `INC-YYYY-NNN`

> Complete within 5 business days of incident resolution. Distribute to stakeholders and CAB.

## 1. Summary

| Field | Value |
|---|---|
| Incident ID |   |
| Severity | SEV-1 / SEV-2 / SEV-3 |
| Date & time started (UTC) |   |
| Date & time resolved (UTC) |   |
| Duration |   |
| Affected services |   |
| Customer impact | (description, scope, count) |
| Business impact | (SLA breach? revenue? reputational?) |
| Incident commander |   |

## 2. Timeline

| Time (UTC) | Event | Actor |
|---|---|---|
| HH:MM | First symptom observed | Monitoring |
| HH:MM | Alert fired | Alertmanager |
| HH:MM | Engineer paged | On-call |
| HH:MM | Initial diagnosis | Eng A |
| HH:MM | Mitigation applied | Eng B |
| HH:MM | Service restored | — |

## 3. Root cause

**Primary cause:**
> _What actually failed, expressed as a single sentence._

**Contributing factors:**
- Factor 1
- Factor 2

**5-whys (or equivalent analysis):**

1. Why did the incident happen?
2. Why did that cause occur?
3. …

## 4. Detection & response

- How was it detected? (alert / customer / synthetic / human)
- Time-to-detect (TTD): _N minutes_
- Time-to-engage (TTE): _N minutes_
- Time-to-mitigate (TTM): _N minutes_
- Time-to-resolve (TTR): _N minutes_

> If TTD > N minutes, propose a detection improvement.

## 5. Corrective actions

| # | Action | Owner | Due | Priority | Status |
|---|---|---|---|---|---|
| 1 |  |  |  | P1/P2/P3 | Open |
| 2 |  |  |  |  | Open |

## 6. Preventive actions

Controls that reduce **likelihood**, **impact**, or **detection time** for similar incidents.

| # | Action | Type (preventive / detective / corrective) | Owner | Due |
|---|---|---|---|---|
| 1 |  |  |  |  |

## 7. What went well

- 

## 8. What didn't go well

- 

## 9. Evidence

- Monitoring screenshots (links)
- Runbook entries used
- Tickets and chat transcripts
- Vendor case numbers (if any)

## 10. Sign-off

| Role | Name | Signature | Date |
|---|---|---|---|
| Author |   |   |   |
| Reviewer |   |   |   |
| Owner (service) |   |   |   |
