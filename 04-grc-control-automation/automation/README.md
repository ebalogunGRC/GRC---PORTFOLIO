# Proof of concept: automated privileged access review

[← Project README](../README.md)

A small Python script (standard library only) that runs five of the detection rules against exported data and produces findings and audit evidence.

## Run it

```bash
cd automation
python3 access_review.py --as-of 2026-12-15
```

## Inputs (`sample-data/`)

| File | Stands in for | In production, pulled from |
|---|---|---|
| `hr_roster.csv` | The source of truth for who works here | HR system API (e.g. Workday) |
| `privileged_access.csv` | Every admin-level account across systems | AWS IAM Identity Center, Kubernetes RBAC, GitHub, database roles |
| `approvals.csv` | Approved access requests | Ticketing system (e.g. Jira) |

## Rules implemented

| Rule | Severity | SLA |
|---|---|---|
| R1 Terminated user still has privileged access | Critical | 24 h, then auto-disable |
| R2 Privileged account with no active owner | High | 72 h |
| R3 Privileged access with no approval record | Medium | 48 h, then revoke |
| R4 Privileged access unused for 90+ days | Low | 30 days |
| R5 Segregation of duties conflict (change + approve deploys) | High | 72 h |

R6–R8 (break-glass use, root account use, automation health) are in the [rules specification](../docs/detection-rules.md) and need live event feeds.

## Outputs (`output/`)
- **`findings.csv`**: one row per finding with severity, recommended action and SLA due time. In production each row opens a ticket.
- **`evidence.json`**: the audit record for the run: population counts, SHA-256 hash of every input file, results by rule, and accounts with no findings.
- **`run-log.txt`**: the console output of the sample run.

## Sample result

```
Privileged accounts reviewed: 8
Findings: 9
  [CRITICAL] R1 terminated_user_with_access   ben.okafor@aws-prod   — terminated 17 days ago
  [CRITICAL] R1 terminated_user_with_access   fay.mensah@aws-prod   — terminated 5 days ago
  [HIGH    ] R2 orphaned_privileged_account   svc-reconcile@payments-db — no owner
  [HIGH    ] R5 segregation_of_duties_conflict eli.novak@github     — can change and approve deploys
  [MEDIUM  ] R3 unapproved_privileged_access  chen.li@k8s-prod      — self-granted, no ticket
  ... (4 more)
```

The two R1 findings are exactly what the quarterly review missed in the last two audits. Under the manual process, they could have kept admin access for up to 90 days.

> This is a proof of concept with sample data. A production version would run on a schedule, read from APIs, store evidence in write-once storage and open tickets automatically (see the [architecture](../docs/architecture.md)).
