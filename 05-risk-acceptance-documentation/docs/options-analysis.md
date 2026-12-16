# Options for the business

[← Project README](../README.md)

| Option | What we do | Cost | Time | Residual risk | Expected annual loss after |
|---|---|---|---|---|---|
| **A · Full replacement** | Replace the system: individual service accounts, MFA, full audit logging, automatic credential rotation | $0.8–1.2M | 12–18 months | Low | under $0.5M |
| **B · Partial remediation** | Keep the system; add database activity monitoring; IP allow-listing; reduce to 3 people; rotate quarterly | $150K | 3 months | Medium | $0.6–1.2M |
| **C · Accept as is** | Document and accept the current state | $0 now | — | High | $2.4–4.2M |
| **D · Accept with quick fixes** | Rotate the password now and quarterly; cut access to 5 named people; budget the fix for FY2027 | $20K + staff time | 2 weeks | High (slightly reduced) | $1.4–2.4M |
| **E · Staged fix (recommended)** | D in 2 weeks; then put the credential in a password vault so people **check it out under their own name** (no one knows the password); add database activity monitoring; remove the password from the config file; then A in FY2027 | $170K now + A next year | 2 weeks / 90 days / FY2027 | Medium, falling to Low | $0.5–1.0M |

## Why I recommend E
- **It fixes accountability, not just exposure.** Option B reduces who knows the password but keeps a shared secret. A vault with individual checkout means every use is tied to a named person, which is what PCI DSS 8.2.2 asks for.
- **It adds detection.** Database activity monitoring turns "we'd never know" into an alert.
- **It's affordable now.** $170K against an expected loss of $2.4–4.2M a year.
- **It doesn't pretend to be the final fix.** The system still needs replacing; E buys time safely and commits budget.

## Why not C
Accepting a multimillion-dollar expected loss when a $20K, two-week fix exists is hard to defend to a board, an auditor or a regulator after a breach.
