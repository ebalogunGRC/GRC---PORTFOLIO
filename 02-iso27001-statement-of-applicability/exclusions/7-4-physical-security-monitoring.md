# Control 7.4: Physical security monitoring

[← All exclusions](README.md) · [SoA](../soa/statement-of-applicability.md)

## Exclusion statement
Control 7.4 is **not applicable** to CloudNative Analytics Ltd for the current ISMS scope. Owner of this decision: Head of Security.

## Business context
There are no premises for cameras, alarms or guards to watch. Physical monitoring of the data centers that hold customer data is done by AWS and checked through its SOC 2 report.

## How the risk is still covered
| Risk that still exists | Alternative control | How |
|---|---|---|
| Unauthorized physical access to hosting | 5.19 Supplier relationships; 5.23 Cloud services | AWS SOC 2 Type II physical security controls reviewed annually |
| Suspicious activity on systems | 8.16 Monitoring activities | GuardDuty and Security Hub alerting |

## Evidence that the control does not apply
- **EV-30** Proof of no physical premises: Registered-agent address, remote-first HR policy, AWS billing, asset register with no servers
- **EV-11** Supplier register and due diligence: Tiering, AWS SOC 2 review notes, DPAs
- **EV-24** GuardDuty and Security Hub findings log: Triage notes and tickets

## Questions an auditor is likely to ask
**Q: "How would you know if someone tampered with hardware holding your data?"**  
A: We do not own that hardware. AWS monitors its data centers and reports on it in its SOC 2 Type II, which we review. Logically, we monitor our AWS accounts with GuardDuty (8.16).

## When to re-evaluate
This exclusion is reviewed at every management review and immediately if:
- Company-controlled premises or equipment outside AWS
