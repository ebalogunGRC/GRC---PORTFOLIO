# Control intent analysis

[← Project README](../README.md)

## What the control says today
"Managers review privileged access quarterly."

## What it is actually for
**Only the right people hold privileged access, only for as long as they need it, and any exception is found and removed quickly.**

The quarterly review is one *method* of checking this. It is not the goal. An auditor who sees a completed spreadsheet but finds a leaver with admin access has found a failed control, however tidy the spreadsheet.

## Objectives behind the intent

| # | Objective | Measured by | Target |
|---|---|---|---|
| O1 | Leavers lose privileged access fast | Hours from HR termination to access removed | < 24 hours |
| O2 | Every privileged account belongs to an active, named person | % of privileged accounts with an HR-matched owner | 100% (service accounts have a named owner) |
| O3 | Every privileged grant is approved | % of grants with an approval record | 100% |
| O4 | Access stays least-privilege over time | Privileged accounts unused for 90+ days | 0 open longer than 30 days |

## Framework mapping
| Framework | Requirement | What it expects |
|---|---|---|
| SOC 2 | CC6.1, CC6.2, CC6.3 | Logical access restricted, granted on approval, removed when no longer needed |
| PCI DSS v4.0.1 | 7.2.4 | User accounts and privileges reviewed at least every 6 months |
| PCI DSS v4.0.1 | 8.2.5 | Access for terminated users revoked immediately |
| PCI DSS v4.0.1 | 8.2.6 | Inactive accounts removed or disabled within 90 days |

The frameworks set the minimum. Meeting O1–O4 continuously satisfies all of them and leaves a much stronger audit trail.
