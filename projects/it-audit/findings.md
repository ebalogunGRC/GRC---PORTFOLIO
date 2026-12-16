# Audit findings

[← Project README](README.md) · [Live dashboard](https://ebalogungrc.github.io/GRC---PORTFOLIO/projects/it-audit/) · [CSV](../../downloads/03-itgc-testing.csv)

9 of 14 controls had exceptions. Each finding is written as condition, criteria, cause and effect, with a recommendation and management's response.
## ITGC-01 · Access management: Deficiency
**Control:** Leaver accounts are disabled within 1 business day of the HR termination date.

| | |
|---|---|
| **Condition** | 3 of 25 leavers (12%) stayed enabled 6, 9 and 14 business days after termination. |
| **Criteria** | Access Management Standard §4.2: disable within 1 business day. |
| **Cause** | Terminations entered in HR after the effective date do not trigger the IT ticket. |
| **Effect** | Former staff could reach email and SaaS apps containing PHI. |
| **Recommendation** | Trigger deprovisioning from the HR system via SCIM and reconcile leavers weekly. |
| **Management response** | Agreed. SCIM provisioning from Workday to Entra ID planned for January 2027. |
| **Owner · due** | IAM Manager · Jan 31, 2027 |
| **Linked risk** | R-14 |

## ITGC-02 · Access management: Significant deficiency
**Control:** Privileged access to production is reviewed and recertified each quarter.

| | |
|---|---|
| **Condition** | Reviews covered Entra groups only. AWS IAM roles were excluded, and 4 users with AdministratorAccess had left their engineering roles. |
| **Criteria** | Access Management Standard §5.1: all privileged access reviewed quarterly. |
| **Cause** | Review scope was defined in 2023, before most production moved to AWS. |
| **Effect** | Unneeded administrative access to PHI systems went undetected for at least two quarters. |
| **Recommendation** | Add AWS IAM and the support console to the review scope; remove the 4 accounts now. |
| **Management response** | Agreed. Accounts removed on 2026-09-12; scope expanded for the Q4 review. |
| **Owner · due** | IAM Manager · Dec 31, 2026 |
| **Linked risk** | R-01, CIA-02 |

## ITGC-04 · Access management: Deficiency
**Control:** Passwords and MFA settings meet the authentication standard.

| | |
|---|---|
| **Condition** | MFA is enforced for all users, but legacy authentication is allowed for 3 shared mailboxes, which bypasses MFA. |
| **Criteria** | Authentication Standard §2.3: legacy protocols blocked. |
| **Cause** | Exclusion created in 2024 for a scanner-to-email workflow and never removed. |
| **Effect** | Shared mailboxes can be accessed with only a password. |
| **Recommendation** | Replace the scan-to-email workflow with an app registration and remove the exclusion. |
| **Management response** | Agreed. Target end of November 2026. |
| **Owner · due** | IT Operations Manager · Nov 30, 2026 |
| **Linked risk** | R-06, CIA-04 |

## ITGC-05 · Change management: Deficiency
**Control:** Production changes are approved before deployment.

| | |
|---|---|
| **Condition** | 2 of 25 deployments (8%) had no change ticket. Both were emergency fixes deployed by a repository admin. |
| **Criteria** | Change Management Policy §3: every production change approved; emergency changes approved within 2 business days. |
| **Cause** | Admins can bypass branch protection, and the emergency-change process is not followed after hours. |
| **Effect** | Untested or malicious code could reach production without review. |
| **Recommendation** | Remove admin bypass; require retrospective approval of emergency changes within 2 business days. |
| **Management response** | Agreed. Bypass removed 2026-10-20; emergency process retraining scheduled. |
| **Owner · due** | Engineering Director · Dec 31, 2026 |
| **Linked risk** | R-20 |

## ITGC-08 · IT operations: Deficiency
**Control:** Backup jobs are monitored and failures resolved within 2 business days.

| | |
|---|---|
| **Condition** | 1 of 25 sampled days had a failed RDS backup with no ticket; it failed again the next two nights. |
| **Criteria** | Backup Standard §2.2. |
| **Cause** | Failure alerts go to a shared mailbox that is not monitored on weekends. |
| **Effect** | PHI database could have been unrecoverable to the expected point in time. |
| **Recommendation** | Send backup failures to the on-call paging tool. |
| **Management response** | Agreed. Implemented 2026-10-05; evidence to be provided for retest. |
| **Owner · due** | IT Operations Manager · Nov 15, 2026 |
| **Linked risk** | BIA-03 |

## ITGC-09 · IT operations: Significant deficiency
**Control:** Restore tests are performed quarterly for Tier 1 systems.

| | |
|---|---|
| **Condition** | No restore tests were documented in Q1 or Q2. The Q3 test of the EHR hub took 31 hours against a 4-hour RTO. |
| **Criteria** | Backup Standard §3.1: quarterly restore test of each Tier 1 system. |
| **Cause** | No owner assigned for restore testing after a 2025 reorganization. |
| **Effect** | NovaCare cannot show that Tier 1 services can be recovered within committed times. |
| **Recommendation** | Assign the BCDR Manager as owner and schedule quarterly timed restores. |
| **Management response** | Agreed. Q4 test scheduled for 2026-12-10. |
| **Owner · due** | BCDR Manager · Dec 31, 2026 |
| **Linked risk** | R-02, R-13, BIA-02 |

## ITGC-10 · IT operations: Deficiency
**Control:** Critical patches are applied within 15 days of release.

| | |
|---|---|
| **Condition** | In both months, 14–19% of critical findings exceeded 15 days; 7 hosts run an unsupported OS. |
| **Criteria** | Vulnerability Management Standard §4. |
| **Cause** | Ownership of findings is unclear and maintenance windows are limited. |
| **Effect** | Known exploitable vulnerabilities remain on production systems. |
| **Recommendation** | Assign owners by asset tag and escalate overdue criticals to the CISO. |
| **Management response** | Agreed. See POA&M in Project 04. |
| **Owner · due** | IT Operations Manager · Jan 31, 2027 |
| **Linked risk** | VM program |

## ITGC-12 · IT operations: Deficiency
**Control:** Service accounts have a named owner and are reviewed annually.

| | |
|---|---|
| **Condition** | 23 of 86 service accounts (27%) have no owner; 9 have not signed in for over a year. |
| **Criteria** | Access Management Standard §6. |
| **Cause** | No process requires an owner when a service account is created. |
| **Effect** | Unowned accounts may hold excess privilege and are not monitored. |
| **Recommendation** | Assign owners or disable within 30 days; require an owner at creation. |
| **Management response** | Agreed. Owner field made mandatory in the request form. |
| **Owner · due** | IAM Manager · Jan 31, 2027 |
| **Linked risk** | CIA-07 |

## ITGC-13 · Governance: Deficiency
**Control:** Security policies are reviewed and approved annually.

| | |
|---|---|
| **Condition** | 3 standards (cryptography, logging, mobile device) were last approved in 2024. |
| **Criteria** | Policy Management Procedure §2. |
| **Cause** | Review reminders are tracked manually. |
| **Effect** | Staff may follow outdated requirements. |
| **Recommendation** | Track review dates in the GRC tool with automatic reminders. |
| **Management response** | Agreed. |
| **Owner · due** | Compliance Director · Dec 31, 2026 |
| **Linked risk** | CSF GV.PO-01 |
