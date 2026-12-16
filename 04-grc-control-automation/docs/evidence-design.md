# Evidence generation design

[← Project README](../README.md)

The goal: an auditor can pick **any day** in the audit period and see that the control ran, what it checked, what it found and what happened next, without asking anyone to dig through email.

## What every run produces

| Evidence | Contents | Answers the auditor's question |
|---|---|---|
| Run record | Start and end time, rule version (git commit), status | "Did the control run every day?" |
| Population snapshot | Count and list of privileged accounts per system | "Was the population complete?" |
| Input hashes | SHA-256 hash of every source extract | "Has this evidence been changed?" |
| Rule results | Findings per rule, plus accounts with no findings | "What did the control check and find?" |
| Ticket history | Opened, assigned, resolved, by whom, when; auto-revocations | "Were findings fixed on time?" |
| Exceptions | Approved exceptions with approver and expiry | "Who accepted what risk, and until when?" |

The proof of concept writes a run record like this to [`automation/output/evidence.json`](../automation/output/evidence.json).

## Storage
- Written to **S3 with Object Lock (compliance mode)**, so records can't be edited or deleted during retention.
- Kept for **at least 12 months** (covers a SOC 2 Type II period and PCI DSS log retention).
- Auditors get **read-only access** to the evidence bucket and dashboard.

## Quarterly attestation (kept on purpose)
Each quarter, the system generates one summary per manager: their team's privileged access, everything found and fixed that quarter, and open exceptions. The manager confirms it in the ticketing system. This meets PCI DSS 7.2.4's periodic review requirement with far less effort, because the data is already clean.

## Completeness check
Each run compares the number of accounts per source against the 7-day average. A sharp drop means a broken connector, not a cleaner environment (rule R8).
