# Control 7.1: Physical security perimeters

[← All exclusions](README.md) · [SoA](../soa/statement-of-applicability.md)

## Exclusion statement
Control 7.1 is **not applicable** to CloudNative Analytics Ltd for the current ISMS scope. Owner of this decision: Head of Security.

## Business context
CloudNative Analytics has been remote-first since it was founded. It owns or leases no offices, data centers or server rooms, so there is no perimeter for this control to protect. Customer data lives only in AWS eu-west-1, where perimeter security is AWS's responsibility under the shared responsibility model.

## How the risk is still covered
| Risk that still exists | Alternative control | How |
|---|---|---|
| Theft of equipment holding data | 8.1 User endpoint devices | Full-disk encryption and remote wipe through MDM |
| Unauthorized access to customer data | 5.15 Access control; 8.5 Secure authentication | SSO with phishing-resistant MFA; no network-location trust |
| Breach of the hosting data center | 5.23 Cloud services; 5.19 Supplier relationships | AWS SOC 2 Type II reviewed each year |

## Evidence that the control does not apply
- **EV-30** Proof of no physical premises: Registered-agent address, remote-first HR policy, AWS billing, asset register with no servers
- **EV-11** Supplier register and due diligence: Tiering, AWS SOC 2 review notes, DPAs

## Questions an auditor is likely to ask
**Q: "What about the AWS data centers? Aren't they your perimeter?"**  
A: They are AWS's perimeter, not ours. We cannot enter or change them. We rely on them through 5.19 and 5.23 and check AWS's SOC 2 Type II report every year (EV-11).

**Q: "Your staff work from home. Isn't the home office a perimeter?"**  
A: No. Homes are not company facilities and we cannot secure them. We protect the device instead: encrypted, managed laptops (8.1, 7.9) and no customer data stored locally.

## When to re-evaluate
This exclusion is reviewed at every management review and immediately if:
- The company signs a lease or opens any office or co-working space
- Any server, network or storage equipment is installed outside AWS
