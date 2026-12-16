# Residual risk assessment

[← Project README](../README.md)

What can still go wrong after the automation is live.

| # | Risk | Description | Mitigation | Residual |
|---|---|---|---|---|
| RR1 | Incomplete data sources | A new system with admin roles isn't connected, so its accounts are never checked | New-system checklist requires connecting it; quarterly review of the source list | Low |
| RR2 | Identity matching fails | One person has accounts under different emails or names | Report unmatched accounts daily (R2); manual reconciliation of unknowns | Medium |
| RR3 | Automation stops running | A job fails or an API token expires and nobody notices | Heartbeat alert and source-count check (R8) | Low |
| RR4 | Alert fatigue | Too many low-value alerts get ignored | Severity-based routing; monthly tuning; low findings go to managers, not the SOC | Medium |
| RR5 | Manager rubber-stamping | Managers approve everything to stop the reminders | Track approval rates per manager; quarterly attestation shows exactly what was approved | Medium |
| RR6 | The system itself is a target | Its credentials can read access data across all systems and revoke access | Read-only collection role; revoke permission limited to disabling; its own access reviewed by R1–R5 | Low |

## Accepted risk
**RR2, RR4 and RR5 remain Medium.** They depend on people and on data quality, which automation can surface but not fully fix. I would recommend the control owner formally accept them with a 6-month review.
