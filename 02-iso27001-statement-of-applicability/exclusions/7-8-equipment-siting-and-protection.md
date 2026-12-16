# Control 7.8: Equipment siting and protection

[← All exclusions](README.md) · [SoA](../soa/statement-of-applicability.md)

## Exclusion statement
Control 7.8 is **not applicable** to CloudNative Analytics Ltd for the current ISMS scope. Owner of this decision: IT Lead.

## Business context
Equipment siting is about placing servers and network gear safely. We have none outside AWS. Laptops are portable and covered by off-premises and endpoint controls.

## How the risk is still covered
| Risk that still exists | Alternative control | How |
|---|---|---|
| Laptop damage or theft | 7.9 Off-premises assets; 8.1 User endpoint devices | MDM, encryption, remote wipe, home-working guidance |

## Evidence that the control does not apply
- **EV-30** Proof of no physical premises: Registered-agent address, remote-first HR policy, AWS billing, asset register with no servers
- **EV-04** Asset register: Laptop inventory from MDM plus AWS account list

## Questions an auditor is likely to ask
**Q: "Aren't laptops equipment?"**  
A: Yes, and they are covered, but by 7.9 and 8.1, which are written for portable devices. 7.8 is for fixed equipment, which we do not have.

## When to re-evaluate
This exclusion is reviewed at every management review and immediately if:
- Fixed equipment such as network or storage devices is purchased
