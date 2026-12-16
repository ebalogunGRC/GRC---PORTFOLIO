# Control 7.12: Cabling security

[← All exclusions](README.md) · [SoA](../soa/statement-of-applicability.md)

## Exclusion statement
Control 7.12 is **not applicable** to CloudNative Analytics Ltd for the current ISMS scope. Owner of this decision: Platform Lead.

## Business context
Cabling security protects data and power cables from interception or damage. We own no cabling. All data travels over networks we do not control, so we protect the data itself with encryption.

## How the risk is still covered
| Risk that still exists | Alternative control | How |
|---|---|---|
| Interception of data in transit | 8.24 Use of cryptography; 5.14 Information transfer | TLS 1.2+ on every connection; VPN not relied on |

## Evidence that the control does not apply
- **EV-30** Proof of no physical premises: Registered-agent address, remote-first HR policy, AWS billing, asset register with no servers
- **EV-25** Cryptography standard and KMS key policies: Key ownership, rotation, TLS policy

## Questions an auditor is likely to ask
**Q: "Isn't the internet connection at home a form of cabling?"**  
A: It is a network we do not own. That is why we treat every network as untrusted and encrypt everything in transit (8.24).

**Q: "Would you need this control if you opened an office?"**  
A: Only if we installed cabling. It is listed as a re-evaluation trigger.

## When to re-evaluate
This exclusion is reviewed at every management review and immediately if:
- Company-installed cabling in any premises
