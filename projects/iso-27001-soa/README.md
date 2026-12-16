# Project 06: ISO 27001 Statement of Applicability

A risk-driven Statement of Applicability covering all 93 ISO/IEC 27001:2022 Annex A controls. Each control has a decision, the reason it applies, an honest implementation status, an owner and the evidence an auditor would ask for.

**[▶ Open the live dashboard](https://ebalogungrc.github.io/GRC---PORTFOLIO/projects/iso-27001-soa/)** · **[Download the register (CSV)](../../downloads/06-statement-of-applicability.csv)** · [All projects](../../README.md)

**Organization:** NovaCare Health Technologies (fictional) · **Period:** Sep – Oct 2026; status as of Oct 31, 2026 · **Prepared by:** Emmanuel Balogun
**Frameworks:** ISO/IEC 27001:2022 Annex A · ISO/IEC 27002:2022 · HIPAA Security Rule · AICPA SOC 2

---

## Results at a glance
**93** Annex A controls assessed · **92** applicable · **1** excluded, with justification · **54** not yet fully implemented

**Overall rating: Not ready for Stage 2 audit.** 38 of 92 applicable controls are fully in place. Key gaps in access, backup isolation and supplier controls must close before a Stage 2 audit.

## Scope and approach
| | |
|---|---|
| **Objective** | Prepare NovaCare for an ISO 27001:2022 certification audit by deciding, for every Annex A control, whether it applies and how far it is in place. |
| **Scope** | The ISMS covering the patient portal, telehealth app, EHR integration hub, claims service and the corporate IT that supports them. |
| **Approach** | Each control tested against the Project 01 risk register, HIPAA and contractual obligations, then rated for status from evidence, not interviews alone. |
| **Criteria** | ISO/IEC 27001:2022 clause 6.1.3 d): the SoA must list the necessary controls, why they are included, whether they are implemented, and why any are excluded. |

## Key findings
| Ref | Finding | Detail |
|---|---|---|
| 8.13 | **Backups are not protected from ransomware** | Backups sit in the same AWS account as production with no object lock, and the last EHR hub restore took 31 hours against a 4-hour RTO. Linked to R-02 and R-13. |
| 8.2 | **Admin access is permanent and weakly protected** | All 38 privileged roles are permanently assigned and 14 use push MFA. Moving to just-in-time access with phishing-resistant MFA treats R-01. |
| 5.21 | **Four controls exist only on paper** | Supply-chain checks (5.21), labelling (5.13), data masking (8.11) and DLP (8.12) are planned but not built. Each has an owner and a 2027 target. |
| 8.30 | **One control is excluded and defended** | Outsourced development does not apply because all code is written in-house. The exclusion names the evidence and the trigger for revisiting it. |

## Deliverables
| Deliverable | File |
|---|---|
| ✅ Executive summary for leadership | [executive-summary.md](executive-summary.md) |
| ✅ Statement of Applicability (93 controls) | [statement-of-applicability.md](statement-of-applicability.md) |
| ✅ Exclusions and inherited controls | [exclusions.md](exclusions.md) |
| ✅ Controls not yet fully implemented | [gap-treatment.md](gap-treatment.md) |
| ✅ Interactive dashboard | [Live site](https://ebalogungrc.github.io/GRC---PORTFOLIO/projects/iso-27001-soa/) |
| ✅ Register export | [CSV](../../downloads/06-statement-of-applicability.csv) |

## Method
1. Start from the Project 01 risk register and its ISO 27001 Annex A mapping.
2. Add controls required by HIPAA and by SOC 2 and BAA commitments to clinics.
3. For each of the 93 controls, decide applicability and record every reason it applies.
4. Write a defended justification for any exclusion, with evidence and a review trigger.
5. Rate implementation status from evidence: policies, configurations, test results and audit findings.
6. Assign an owner, link to the risks and findings it treats, and feed gaps into the treatment plan.

### Status definitions
| Status | Meaning |
|---|---|
| Implemented | In place and operating, with evidence an auditor can test |
| Partially implemented | Designed and partly working, with known gaps or audit exceptions |
| Planned | Approved and owned, but not yet built |
| Excluded | Not applicable to NovaCare, with a defended justification |

## Connected workstreams
- [Enterprise Cybersecurity Risk Assessment](../risk-assessment/README.md)
- [IT General Controls Audit](../it-audit/README.md)
- [NIST CSF 2.0 Gap Assessment](../gap-assessment/README.md)
- [Vulnerability Management & POA&M](../vulnerability-management/README.md)
- [Third-Party Risk Management Review](../third-party-risk/README.md)

## Reflection
**Why exclude only one control?**  
NovaCare has offices, on-premises servers and its own developers, so almost every control applies. Excluding controls just to make the list shorter would not survive an audit.

**How did you decide each status?**  
From evidence only. If I couldn't point to proof an auditor could test, the control is Partially implemented or Planned, not Implemented.

**How does the SoA use the risk assessment?**  
Every risk in Project 01 maps to Annex A controls, so the SoA shows which controls treat which risks and which gaps leave a risk open.

**What would change if NovaCare moved fully to the cloud?**  
Physical controls for the office and server room would be candidates for exclusion, with AWS inheriting data center controls, as in my separate CloudNative Analytics SoA.
