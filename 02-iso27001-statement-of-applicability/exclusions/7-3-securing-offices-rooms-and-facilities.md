# Control 7.3: Securing offices, rooms and facilities

[← All exclusions](README.md) · [SoA](../soa/statement-of-applicability.md)

## Exclusion statement
Control 7.3 is **not applicable** to CloudNative Analytics Ltd for the current ISMS scope. Owner of this decision: Head of Security.

## Business context
There are no offices, rooms or facilities to secure. Staff meet in person a few times a year in hired venues, where no equipment or data is left behind.

## How the risk is still covered
| Risk that still exists | Alternative control | How |
|---|---|---|
| Equipment theft | 8.1 User endpoint devices; 7.9 Off-premises assets | Encrypted laptops, MDM, remote wipe |
| Documents left in shared spaces | 5.10 Acceptable use; 7.7 Clear desk | No printing of customer data; screen lock |

## Evidence that the control does not apply
- **EV-30** Proof of no physical premises: Registered-agent address, remote-first HR policy, AWS billing, asset register with no servers
- **EV-05** Acceptable Use and Remote Working Policy: Signed by all staff

## Questions an auditor is likely to ask
**Q: "What about the meeting spaces you rent for company events?"**  
A: They hold no company equipment or data between sessions. Laptops stay with their users and data stays in AWS.

**Q: "How do you prove there are no offices?"**  
A: The company is registered at a registered-agent address, the HR policy is remote-first, and finance records show no rent or facilities costs (EV-30).

## When to re-evaluate
This exclusion is reviewed at every management review and immediately if:
- A permanent or long-term meeting space is rented
- Company equipment is stored anywhere other than with an employee
