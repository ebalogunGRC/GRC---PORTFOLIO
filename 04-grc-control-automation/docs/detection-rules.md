# Detection rules specification

[← Project README](../README.md)

8 rules. R1–R5 are built in the [proof of concept](../automation/access_review.py).

| Rule | Detects | Trigger | Severity | SLA | Automatic action |
|---|---|---|---|---|---|
| R1 | Terminated employee still has privileged access | Daily | Critical | 24 h | Ticket, alert, **auto-disable** at SLA |
| R2 | Privileged account with no active, named owner | Daily | High | 72 h | Ticket; owner must claim or it is disabled |
| R3 | Privileged access with no approval record | Real time + daily | Medium | 48 h | Manager asked to approve; **auto-revoke** if not |
| R4 | Privileged access unused for 90+ days | Weekly | Low | 30 days | Manager asked to confirm need |
| R5 | One person holds conflicting roles (change and approve production deploys) | Daily | High | 72 h | Ticket; exception needs CISO approval |
| R6 | Break-glass account used | Real time | High | 24 h | Alert; user must file a reason; reviewed next business day |
| R7 | AWS root account used | Real time | Critical | Immediate | Page on-call security |
| R8 | Automation health: a run failed, or a source returned zero or far fewer accounts than usual | Each run | High | 24 h | Alert to control owner |

## Rule definitions

```yaml
- id: R1
  name: terminated_user_with_access
  trigger: daily_scan
  condition:
    - hr_status == "terminated"
    - termination_date < today
    - privilege_level == "admin"
  action: {severity: critical, create_ticket: true, alert: "#security-ops", auto_disable_after: 24h}

- id: R2
  name: orphaned_privileged_account
  trigger: daily_scan
  condition:
    - privilege_level == "admin"
    - hr_match == null
  action: {severity: high, create_ticket: true, require_owner_within: 72h}

- id: R3
  name: unapproved_privileged_access
  trigger: [cloudtrail_event, daily_scan]
  condition:
    - privilege_level == "admin"
    - approval_ticket == null
  action: {severity: medium, notify_manager: true, auto_revoke_if_not_approved_within: 48h}

- id: R4
  name: dormant_privileged_access
  trigger: weekly_scan
  condition:
    - privilege_level == "admin"
    - last_used <= today - 90d
  action: {severity: low, notify_manager: true, recommend_removal: true, sla: 30d}

- id: R5
  name: segregation_of_duties_conflict
  trigger: daily_scan
  condition:
    - person holds any role in [org-owner, repo-admin]
    - person holds any role in [DeployApprover]
  action: {severity: high, create_ticket: true, exception_requires: CISO}

- id: R6
  name: break_glass_used
  trigger: cloudtrail_event
  condition:
    - assumed_role == "BreakGlassAdmin"
  action: {severity: high, alert: "#security-ops", require_reason_within: 24h}

- id: R7
  name: root_account_used
  trigger: cloudtrail_event
  condition:
    - user_identity.type == "Root"
  action: {severity: critical, page: security-on-call}

- id: R8
  name: automation_health
  trigger: every_run
  condition:
    - run_status != "success" OR source_account_count == 0 OR source_account_count < 0.8 * 7_day_average
  action: {severity: high, alert: control-owner}
```

## Tuning
- **False positives** (e.g. a contractor not in HR) are fixed at the source by adding them to the HR system or a contractor register, never by muting the rule.
- **Every rule change** goes through pull-request review and is logged as evidence.
