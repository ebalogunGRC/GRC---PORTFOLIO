# 5-minute demo script: the automation flow

[← Project README](../README.md)

**1 · The problem (45 sec)** — *Show [failure-mode-analysis.md](failure-mode-analysis.md).*
"DataStream failed its privileged access review in two audits. Every quarter someone exported users into a spreadsheet and emailed managers. If a manager didn't reply, access was assumed approved. A leaver could keep admin access for 90 days."

**2 · The intent (30 sec)** — *Show [control-intent.md](control-intent.md).*
"The control isn't really 'do a quarterly review'. It's 'only the right people have admin access, all the time.' So I designed for that."

**3 · The design (1 min)** — *Show the diagram in [architecture.md](architecture.md).*
"Every day the system pulls admin accounts from AWS, Kubernetes, GitHub and the databases, matches them to HR, runs the rules, opens tickets, and stores evidence that can't be changed."

**4 · Live demo (1 min 30 sec)** — *Open Terminal. Run:* `cd automation` *then* `python3 access_review.py --as-of 2026-12-15`
"Here's my proof of concept with sample data. It checked 8 admin accounts and found 9 issues. Two are critical: Ben and Fay have left the company but still have production admin access. It also found a database account with no owner, an engineer who can both change and approve deployments, and one who gave himself cluster admin."

**5 · Evidence (45 sec)** — *Open* `automation/output/evidence.json`.
"This is what an auditor gets for every run: how many accounts were checked, a fingerprint of each input file so they know it wasn't changed, and the results by rule."

**6 · Close (30 sec)** — *Show [manual-vs-automated.md](manual-vs-automated.md).*
"Not everything is automated. Deciding if someone needs admin access stays with their manager. Automate the checking and chasing; keep people for judgment."
