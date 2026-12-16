# Control 7.11: Supporting utilities

[← All exclusions](README.md) · [SoA](../soa/statement-of-applicability.md)

## Exclusion statement
Control 7.11 is **not applicable** to CloudNative Analytics Ltd for the current ISMS scope. Owner of this decision: Platform Lead.

## Business context
Supporting utilities (power, cooling, connectivity) protect processing facilities. We have no processing facilities. AWS provides utilities for hosting; home internet outages affect individuals, not the service.

## How the risk is still covered
| Risk that still exists | Alternative control | How |
|---|---|---|
| Power or cooling failure at hosting | 5.19 Supplier relationships; 8.14 Redundancy | AWS SOC 2; multi-AZ deployment |
| Home internet outage | 6.7 Remote working | Mobile hotspot allowance; work can move to another person |

## Evidence that the control does not apply
- **EV-30** Proof of no physical premises: Registered-agent address, remote-first HR policy, AWS billing, asset register with no servers
- **EV-11** Supplier register and due diligence: Tiering, AWS SOC 2 review notes, DPAs
- **EV-14** Business continuity and DR plan: RTO/RPO, cross-region restore test

## Questions an auditor is likely to ask
**Q: "What happens if an engineer loses power during an incident?"**  
A: Incident response has a named backup for every role, and the on-call rotation covers two people (5.24). One home outage does not affect the service.

## When to re-evaluate
This exclusion is reviewed at every management review and immediately if:
- Any company-run processing facility, including a small office network
