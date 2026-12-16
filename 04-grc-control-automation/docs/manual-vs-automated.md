# Manual vs automated comparison

[← Project README](../README.md)

| Activity | Today | Future | Automated? | Why |
|---|---|---|---|---|
| Collect privileged accounts | Manual export each quarter | Daily API pull + real-time events | ✅ Yes | Machines are faster and complete |
| Match accounts to people | By eye in a spreadsheet | HR matching by email and ID | ✅ Yes | Consistent, every day |
| Detect leavers with access | At the quarterly review | Within 24 h (R1) | ✅ Yes | Biggest risk; must be fast |
| Detect unapproved grants | Not done | Real time (R3) | ✅ Yes | Closes the 90-day blind spot |
| Chase non-responding managers | Email reminders | Auto-revoke after 48 h | ✅ Yes | Silence no longer means approval |
| Create and track tickets | By hand | Automatic, with SLA | ✅ Yes | No backlog hiding |
| Produce audit evidence | Spreadsheets and emails | Every run, write-once storage | ✅ Yes | Auditable any day |
| **Decide if a person *needs* admin access** | Manager | Manager | ❌ No | Only the manager knows the job. The system asks; the human decides. |
| **Approve SoD exceptions** | — | CISO | ❌ No | Accepting risk is a business decision |
| **Review break-glass use** | — | Security on-call | ❌ No | Needs context about the incident |
| **Investigate a leaver's activity after termination** | — | Security | ❌ No | Requires judgment about what was accessed and why |
| **Change the rules** | — | GRC + Security, via code review | ❌ No | Rules encode risk appetite, which people own |

**Principle:** automate collection, detection, chasing and evidence. Keep people for judgment, risk acceptance and investigation.
