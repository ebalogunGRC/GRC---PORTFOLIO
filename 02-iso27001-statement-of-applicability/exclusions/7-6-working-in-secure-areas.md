# Control 7.6: Working in secure areas

[← All exclusions](README.md) · [SoA](../soa/statement-of-applicability.md)

## Exclusion statement
Control 7.6 is **not applicable** to CloudNative Analytics Ltd for the current ISMS scope. Owner of this decision: Head of Security.

## Business context
Secure areas are rooms with extra controls, such as server rooms. CloudNative Analytics has no such areas.

## How the risk is still covered
| Risk that still exists | Alternative control | How |
|---|---|---|
| Privileged work on production | 8.2 Privileged access; 8.18 Privileged utilities | Time-limited admin roles, logged break-glass access |

## Evidence that the control does not apply
- **EV-30** Proof of no physical premises: Registered-agent address, remote-first HR policy, AWS billing, asset register with no servers
- **EV-09** AWS IAM Identity Center permission sets: Roles, assignments, break-glass accounts

## Questions an auditor is likely to ask
**Q: "Where do engineers do sensitive production work?"**  
A: From their managed laptops through privileged roles that are approved, time-limited and logged. The control point is the role, not a room (8.2).

## When to re-evaluate
This exclusion is reviewed at every management review and immediately if:
- A secure area such as a server or equipment room is created
