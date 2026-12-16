# Control 7.2: Physical entry

[← All exclusions](README.md) · [SoA](../soa/statement-of-applicability.md)

## Exclusion statement
Control 7.2 is **not applicable** to CloudNative Analytics Ltd for the current ISMS scope. Owner of this decision: Head of Security.

## Business context
Physical entry controls (badges, reception, visitor logs) protect premises. CloudNative Analytics has none. Logical entry to systems is the real risk and is handled by access control.

## How the risk is still covered
| Risk that still exists | Alternative control | How |
|---|---|---|
| Unauthorized access to customer data | 5.15 Access control; 5.18 Access rights | Okta SSO, role-based access, quarterly reviews |
| Ex-employee access | 6.5 Termination responsibilities | Same-day deprovisioning in Okta |

## Evidence that the control does not apply
- **EV-30** Proof of no physical premises: Registered-agent address, remote-first HR policy, AWS billing, asset register with no servers
- **EV-08** Okta configuration export: SSO, MFA policy, lifecycle hooks

## Questions an auditor is likely to ask
**Q: "How do you control who gets into your systems if there's no front door?"**  
A: Every login goes through Okta with phishing-resistant MFA. That is our entry point, and it is covered by 5.15, 5.16 and 8.5.

**Q: "What about visitors to a co-working space?"**  
A: We do not use co-working spaces for company work. If we start, this exclusion is reassessed (see triggers).

## When to re-evaluate
This exclusion is reviewed at every management review and immediately if:
- Any company-controlled premises are used, even part-time
