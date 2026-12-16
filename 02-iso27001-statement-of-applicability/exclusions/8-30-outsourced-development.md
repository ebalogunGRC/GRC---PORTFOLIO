# Control 8.30: Outsourced development

[← All exclusions](README.md) · [SoA](../soa/statement-of-applicability.md)

## Exclusion statement
Control 8.30 is **not applicable** to CloudNative Analytics Ltd for the current ISMS scope. Owner of this decision: CTO.

## Business context
All software is designed, built and tested by employees. The supplier register lists no development contractors or agencies. Supply-chain risk from open-source code is real, but it is handled by 5.21 and 8.28, not by this control.

## How the risk is still covered
| Risk that still exists | Alternative control | How |
|---|---|---|
| Insecure code reaching production | 8.25 Secure development life cycle; 8.28 Secure coding; 8.29 Security testing | PR review, SAST, dependency scanning, annual pen test |
| Malicious open-source package | 5.21 ICT supply chain | Dependency scanning in CI |

## Evidence that the control does not apply
- **EV-11** Supplier register and due diligence: Tiering, AWS SOC 2 review notes, DPAs
- **EV-16** HR onboarding and offboarding records: Background checks, contracts, NDAs, leaver checklist

## Questions an auditor is likely to ask
**Q: "Do you use any freelancers or contractors for code?"**  
A: No. The supplier register (EV-11) and HR records (EV-16) show none. If that changes, this control comes back into scope before the work starts.

**Q: "Isn't open-source software a kind of outsourced development?"**  
A: No. ISO 27002 treats it as supply chain. We cover it under 5.21 with dependency scanning.

## When to re-evaluate
This exclusion is reviewed at every management review and immediately if:
- Any contractor, agency or freelancer writes code for the company
- An acquisition brings in an external development team
