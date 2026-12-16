# 5-minute script: presenting to the CFO

[← Project README](../README.md)

Record this as if you're talking to the CFO. Calm, plain, no jargon.

**1 · The ask (30 sec)** — *Show [the risk acceptance](risk-acceptance-RA-2026-017.md), section 1.*
"I need a decision from you on a risk in PaymentReconciler, the system you own. I'll explain it in 5 minutes, give you options, and recommend one."

**2 · The problem (1 min)** — *Show [risk-description.md](risk-description.md).*
"The system's database uses one master password. Fifteen people know it, it hasn't changed in 18 months, and it's saved in a file on the server. The database doesn't record who uses it. If someone copied card data or changed payment records, we couldn't tell who did it or what they took."

**3 · What it could cost (1 min)** — *Show the impact table in [likelihood-and-impact.md](likelihood-and-impact.md).*
"I estimate a 20 to 35 percent chance of a problem in the next year. If it happens, the most likely cost is 10 to 15 million dollars. The biggest part is customers leaving. Put together, that's an expected loss of roughly 2 to 4 million dollars a year."

**4 · Your options (1 min)** — *Show [options-analysis.md](options-analysis.md).*
"You have five options. Replacing the system costs about a million and takes over a year. Doing nothing costs nothing today but leaves the full risk. I recommend option E: change the password and cut it to 5 people within 2 weeks, then, within 90 days, put it in a vault so people check it out under their own name and nobody knows it, and add monitoring. That's 170 thousand dollars. Then replace the system next year."

**5 · What still remains (45 sec)** — *Show section 6.*
"Even after that, there's still no MFA on the database, and monitoring detects problems rather than preventing them. And this acceptance doesn't make us PCI compliant; we'll report that to the assessor."

**6 · The decision (45 sec)** — *Show sections 7 and 8.*
"If you agree, you sign here, along with the CISO and Head of Compliance. The acceptance lasts 6 months and is void if the 2-week or 90-day steps are missed. We'll review together at 90 days."
