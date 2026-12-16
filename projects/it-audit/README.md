# Project 03: IT General Controls Audit

An internal audit of 14 IT general controls over access, change management, IT operations and governance. Each control was tested for design and operating effectiveness with a defined sample, and every exception is written up as condition, criteria, cause and effect with a management response.

**[▶ Open the live dashboard](https://ebalogungrc.github.io/GRC---PORTFOLIO/projects/it-audit/)** · **[Download the register (CSV)](../../downloads/03-itgc-testing.csv)** · [All projects](../../README.md)

**Organization:** NovaCare Health Technologies (fictional) · **Period:** Fieldwork Jun – Sep 2026 (period under review Jan 1 – Aug 31, 2026) · **Prepared by:** Emmanuel Balogun
**Frameworks:** COSO 2013 · NIST SP 800-53 Rev. 5 · AICPA TSC (SOC 2) · IIA Global Internal Audit Standards

---

## Results at a glance
**14** controls tested · **5** operating effectively · **9** deficiencies, 2 of them significant · **273** items inspected, 39 exceptions

**Overall rating: Needs major improvement.** Change management and training controls work. Two significant deficiencies, in privileged access review and restore testing, need correction before the next SOC 2 period.

## Scope and approach
| | |
|---|---|
| **Objective** | Give the audit committee assurance that ITGCs supporting PHI systems and the SOC 2 report operate effectively. |
| **Scope** | Entra ID, AWS production accounts, GitHub deployment pipeline, AWS Backup, SIEM, and the policy library. |
| **Approach** | Inquiry, inspection and reperformance. Samples drawn at random from system-generated populations. |
| **Criteria** | NovaCare policies and standards, mapped to NIST SP 800-53 and the SOC 2 common criteria. |

## Key findings
| Ref | Finding | Detail |
|---|---|---|
| ITGC-02 | **Privileged access reviews skip AWS entirely** | Reperforming the Q2 review found 4 engineers who had changed roles but kept AdministratorAccess in production. Management removed them on Sep 12. |
| ITGC-09 | **Tier 1 restore tests were not performed** | No tests in Q1 or Q2. The Q3 EHR hub restore took 31 hours against a 4-hour RTO. |
| ITGC-01, ITGC-12 | **Account lifecycle depends on manual steps** | 12% of sampled leavers stayed active for 6–14 days, and 27% of service accounts have no owner. |
| ITGC-05 | **Admins could bypass deployment controls** | 2 of 25 deployments had no change ticket. The bypass was removed during fieldwork. |

## Deliverables
| Deliverable | File |
|---|---|
| ✅ Executive summary for leadership | [executive-summary.md](executive-summary.md) |
| ✅ Test results and procedures (14 ITGCs) | [test-results.md](test-results.md) |
| ✅ Findings: condition, criteria, cause, effect | [findings.md](findings.md) |
| ✅ Interactive dashboard | [Live site](https://ebalogungrc.github.io/GRC---PORTFOLIO/projects/it-audit/) |
| ✅ Register export | [CSV](../../downloads/03-itgc-testing.csv) |

## Method
1. Walk through each control with its owner to confirm design.
2. Obtain a complete, system-generated population and confirm its completeness.
3. Select a random sample sized to the control frequency.
4. Inspect or reperform each sample item and document exceptions.
5. Write findings in condition, criteria, cause, effect form and agree management responses.
6. Retest remediated controls before closing findings.

### Sample sizes and ratings
| Frequency | Sample | Rating used |
|---|---|---|
| Annual | 1 | Effective: no exceptions |
| Quarterly | 2 | Deficiency: exception or design gap, limited impact |
| Monthly | 2 | Significant deficiency: control not operating; PHI or report at risk |
| Weekly | 5 | — |
| Daily / per event | 25 | — |

## Connected workstreams
- [Enterprise Cybersecurity Risk Assessment](../risk-assessment/README.md)
- [Vulnerability Management & POA&M](../vulnerability-management/README.md)
- [NIST CSF 2.0 Gap Assessment](../gap-assessment/README.md)

## Reflection
**How did you choose sample sizes?**  
By how often the control runs: larger samples for controls that run many times (like deployments or leavers), smaller ones for quarterly or annual controls, in line with common audit guidance.

**What makes a finding strong?**  
Condition, criteria, cause and effect. The cause matters most, because fixing the cause stops the problem coming back. For leavers, the cause was late HR entries not triggering the IT ticket.

**Deficiency or significant deficiency: how did you decide?**  
By the effect. The privileged access review and restore testing failures could each lead to serious harm on their own, so they were rated significant.

**What would you do next?**  
Retest each deficiency after management's fix date and close it only with new evidence.
