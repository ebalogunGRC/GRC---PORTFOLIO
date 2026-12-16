# Project 01: Enterprise Cybersecurity Risk Assessment

A FY2026 enterprise risk assessment for NovaCare Health Technologies: 25 cybersecurity risks scored on a 5×5 likelihood-and-impact scale, each with a treatment decision, accountable owner, control mapping and target residual score. It also serves as the company's HIPAA risk analysis of record.

**[▶ Open the live dashboard](https://ebalogungrc.github.io/GRC---PORTFOLIO/projects/risk-assessment/)** · **[Download the register (CSV)](../../downloads/01-risk-register.csv)** · [All projects](../../README.md)

**Organization:** NovaCare Health Technologies (fictional) · **Period:** Feb – Apr 2026; status as of Oct 31, 2026 · **Prepared by:** Emmanuel Balogun
**Frameworks:** NIST SP 800-30 Rev. 1 · NIST SP 800-53 Rev. 5 · ISO/IEC 27001:2022 · HIPAA §164.308(a)(1)

---

## Results at a glance
**25** risks assessed across 10 domains · **4** rated Critical before treatment · **52%** reduction in aggregate risk points once treatments are complete · **2** High residual risks formally accepted by executives

**Overall rating: Needs major improvement.** Exposure is concentrated in identity, backups and internet-facing systems. Every risk has an owner and a treatment decision: 3 are complete, 17 in progress and 3 not yet started.

## Scope and approach
| | |
|---|---|
| **Objective** | Identify and prioritize the cybersecurity risks that could disrupt patient services or expose PHI, and agree treatment with owners. |
| **Scope** | All production systems, the corporate Microsoft 365 tenant, endpoints, and the 14 vendors with PHI access. |
| **Approach** | Asset and threat workshops with 9 risk owners, review of prior audit and pen-test results, scoring per NIST SP 800-30 Appendix G–I. |
| **Criteria** | Risk appetite: target residual ≤ 9 (Moderate). Any High residual needs written acceptance by an executive. |

## Key findings
| Ref | Finding | Detail |
|---|---|---|
| R-01 | **Privileged identities are the single largest exposure** | All 38 administrator roles are permanent and 14 rely on push MFA. One phished admin could reach every PHI system. Phishing-resistant MFA and just-in-time elevation reduce the score from 20 to 8. |
| R-02, R-13 | **NovaCare cannot yet prove it can recover from ransomware** | Backups sit in the production AWS account without immutability, and the last EHR hub restore took 31 hours against a 4-hour objective. |
| R-04, R-11 | **Known, exploitable weaknesses are reachable today** | A Log4j-vulnerable gateway is internet-facing and 11 live credentials were found in code. Both have containment in place and fixes due by year end. |
| R-05, R-16 | **Two High residual risks were accepted, on the record** | The EHR partner's qualified SOC 2 and the single-region AWS design remain above appetite. The COO and CTO signed time-bound acceptances with review dates. |

## Deliverables
| Deliverable | File |
|---|---|
| ✅ Executive summary for leadership | [executive-summary.md](executive-summary.md) |
| ✅ Risk register (25 risks, full records) | [risk-register.md](risk-register.md) |
| ✅ Heat map, before and after treatment | [heat-map.md](heat-map.md) |
| ✅ Treatment plan by due date | [treatment-plan.md](treatment-plan.md) |
| ✅ Interactive dashboard | [Live site](https://ebalogungrc.github.io/GRC---PORTFOLIO/projects/risk-assessment/) |
| ✅ Register export | [CSV](../../downloads/01-risk-register.csv) |

## Method
1. Confirm scope, assets and data flows with system owners.
2. Identify threat events and the specific vulnerabilities or conditions that enable them.
3. Record existing controls and rate likelihood (1–5) and impact (1–5) using the criteria table.
4. Agree a treatment (mitigate, transfer, avoid, accept) and a target residual score with each owner.
5. Map treatments to NIST SP 800-53 and ISO 27001 Annex A controls; log acceptances above appetite.
6. Track status monthly and re-score when a treatment is verified.

### Score bands
| Band | Score | Required response |
|---|---|---|
| Critical | 20–25 | Escalate to executive team; treatment plan within 15 days |
| High | 10–16 | Treatment plan within 30 days, or executive acceptance |
| Moderate | 5–9 | Owner-managed treatment; within appetite |
| Low | 1–4 | Monitor during annual review |

## Connected workstreams
- [IT General Controls Audit](../it-audit/README.md)
- [NIST CSF 2.0 Gap Assessment](../gap-assessment/README.md)
- [Vulnerability Management & POA&M](../vulnerability-management/README.md)
- [Third-Party Risk Management Review](../third-party-risk/README.md)

## Reflection
**Which risk was hardest to score?**  
R-05, the EHR partner breach. Likelihood depends on another company's controls, which I can't test directly. I scored it from their qualified SOC 2 opinion and the any-to-any VPN tunnel, then wrote down that assumption so it can be challenged.

**Why did you accept some residual risk instead of fixing everything?**  
Some fixes cost more than the risk they remove, or depend on a vendor. Leadership can accept risk, but only formally, with a named approver and a review date. That is why R-05 and R-16 show 'Residual accepted', not 'Closed'.

**What would you do differently next time?**  
Run short scoring workshops with each risk owner instead of scoring alone first. Owners know their systems better, and they commit more to plans they helped score.

**How does this connect to the other projects?**  
It is the hub. Audit findings, vulnerabilities, vendor issues and ISO control gaps all point back to a risk ID here, so leadership sees one picture instead of five separate lists.
