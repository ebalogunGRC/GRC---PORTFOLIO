# Current-state failure mode analysis

[← Project README](../README.md)

## The manual process, step by step

| Step | Action | Owner | How it fails | How long until someone notices |
|---|---|---|---|---|
| 1 | Export AWS IAM users | GRC Analyst | Misses accounts in some of the AWS accounts; IAM Identity Center and IAM users exported separately | Next audit |
| 2 | Export application, Kubernetes and database admins | GRC Analyst | Different formats; some systems forgotten entirely | Never, if forgotten |
| 3 | Merge into one spreadsheet | GRC Analyst | Copy and paste errors; several versions in circulation | Rarely |
| 4 | Send to managers | GRC Analyst | Out-of-date org chart sends lists to the wrong manager | When a manager replies "not mine" |
| 5 | Manager review | Manager | No reply; or "approve all" without looking | **Not detected** |
| 6 | Collect responses | GRC Analyst | Lost emails; partial answers; no reply treated as approval | **Not detected** |
| 7 | Create remediation tickets | GRC Analyst | Done days or weeks later, by hand | Next review |
| 8 | Remove access | IT Admin | Ticket sits in a backlog; removal done in one system but not another | Next review, 90 days later |

## Failure modes and their impact

| Failure | Impact | Detected today? |
|---|---|---|
| Terminated employee keeps admin access | Up to 90 days of unauthorized production access | Only at the next review |
| Manager doesn't respond | Access is assumed approved | No |
| Spreadsheet data is stale | Decisions made on last month's data | No |
| Remediation ticket ignored | Access stays | Maybe at the next review |
| New admin added after the review | Not reviewed for up to 90 days | Next quarterly review |
| Same person has accounts in several systems | Can't see their combined access, so SoD conflicts are missed | No |

## Root cause
The process checks access **at a point in time**, using **copies** of data, and depends on **people replying to email**. All three are why it failed the last two audits.
