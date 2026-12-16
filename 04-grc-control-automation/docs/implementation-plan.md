# Implementation approach

[← Project README](../README.md)

**Recommendation:** build in three 30-day phases, starting with the rule that would have prevented the last two audit failures.

| Phase | Days | Deliver | Done when |
|---|---|---|---|
| **1 · Leavers first** | 0–30 | HR + AWS connectors; R1, R2; tickets and Slack alerts; evidence written to S3 | R1 runs daily for 30 days with no missed run |
| **2 · Full coverage** | 31–60 | Kubernetes, GitHub, database connectors; R3, R4, R5; auto-revoke for R1 and R3 (after a 2-week alert-only period) | All privileged systems connected; false-positive rate under 10% |
| **3 · Real time and audit-ready** | 61–90 | CloudTrail events; R6, R7, R8; auditor dashboard; quarterly manager attestation | External auditor walks through the evidence for a sample of days |

## People
- **Control owner:** Head of Security
- **Build:** 1 cloud engineer (about 50% for 90 days) with GRC Analyst support on rules and evidence
- **Change management:** tell managers before auto-revoke starts; give them a 2-week warning period

## Cost
Mostly engineering time. AWS running costs (Lambda, EventBridge, S3) are small at this scale.

## Success measures
| Measure | Today | Target at day 90 |
|---|---|---|
| Time to remove a leaver's admin access | Up to 90 days | < 24 hours |
| Privileged grants with approval record | Unknown | 100% |
| Audit exceptions on this control | 2 audits failed | 0 |
| Hours of GRC effort per quarter | ~40 (estimate) | ~5 (attestation only) |
