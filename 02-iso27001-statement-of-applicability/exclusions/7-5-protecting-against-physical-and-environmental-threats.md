# Control 7.5: Protecting against physical and environmental threats

[← All exclusions](README.md) · [SoA](../soa/statement-of-applicability.md)

## Exclusion statement
Control 7.5 is **not applicable** to CloudNative Analytics Ltd for the current ISMS scope. Owner of this decision: Head of Security.

## Business context
Fire, flood and other environmental threats affect facilities. We have no facilities. The hosting environment is protected by AWS, and our real exposure, losing a region, is treated through continuity controls.

## How the risk is still covered
| Risk that still exists | Alternative control | How |
|---|---|---|
| Loss of the hosting region | 5.30 ICT readiness; 8.13 Backup; 8.14 Redundancy | Multi-AZ, cross-account backups, cross-region restore test |
| Damage to a laptop at home | 8.1 User endpoint devices; 8.13 Backup | No customer data stored locally; laptop replaced within 2 days |

## Evidence that the control does not apply
- **EV-30** Proof of no physical premises: Registered-agent address, remote-first HR policy, AWS billing, asset register with no servers
- **EV-11** Supplier register and due diligence: Tiering, AWS SOC 2 review notes, DPAs
- **EV-14** Business continuity and DR plan: RTO/RPO, cross-region restore test

## Questions an auditor is likely to ask
**Q: "Environmental threats still exist. Why is this not applicable?"**  
A: The threats exist, but not to facilities we control. For hosting, AWS carries the control and we verify it (5.19). For our own exposure, losing a region, we use 5.30 and 8.14.

**Q: "What if an employee's home floods?"**  
A: The laptop is a replaceable device with no unique data on it. Everything lives in AWS and Google Workspace, so the impact is one person's downtime, not data loss.

## When to re-evaluate
This exclusion is reviewed at every management review and immediately if:
- Any on-premises processing or storage is introduced
- A risk review shows data held on endpoints that is not stored elsewhere
