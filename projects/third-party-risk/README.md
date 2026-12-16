# Project 05: Third-Party Risk Management Review

A risk-based review of 12 of NovaCare's 62 vendors, including every Tier 1 supplier. Vendors are tiered by what they can reach, assessed against their SOC 2, ISO and questionnaire evidence, and given a documented decision with conditions.

**[▶ Open the live dashboard](https://ebalogungrc.github.io/GRC---PORTFOLIO/projects/third-party-risk/)** · **[Download the register (CSV)](../../downloads/05-vendor-reviews.csv)** · [All projects](../../README.md)

**Organization:** NovaCare Health Technologies (fictional) · **Period:** Jul – Sep 2026; status as of Oct 31, 2026 · **Prepared by:** Emmanuel Balogun
**Frameworks:** NIST CSF 2.0 GV.SC · NIST SP 800-161 Rev. 1 · AICPA SOC 2 · Shared Assessments SIG · HIPAA §164.308(b)

---

## Results at a glance
**12** vendors reviewed · **5** Tier 1 critical vendors · **4** with High residual risk · **1** PHI vendor without a BAA

**Overall rating: Needs improvement.** Half the vendors reviewed are well controlled. Six need conditions or remediation, and one handles PHI without a business associate agreement.

## Scope and approach
| | |
|---|---|
| **Objective** | Establish a repeatable tiering and review process and clear the backlog of unreviewed critical vendors. |
| **Scope** | 12 vendors: all Tier 1 vendors, every vendor with PHI access, and a sample of lower tiers. |
| **Approach** | Inherent-risk questionnaire for tiering, review of SOC reports (opinion, exceptions, CUECs, bridge letters), contract and BAA checks. |
| **Criteria** | Tier 1 reassessed annually, Tier 2 every 2 years, Tier 3–4 at renewal. PHI access requires a signed BAA. |

## Key findings
| Ref | Finding | Detail |
|---|---|---|
| TPR-02 | **The EHR partner's SOC 2 opinion is qualified** | Shared admin accounts at Clinilink, plus an any-to-any VPN tunnel into NovaCare's hub. Approved only with a corrective action plan and network restriction. |
| TPR-06 | **PHI is in a support tool with no BAA** | Agents attach patient documents in Helpdesko. Renewal is blocked until a BAA is signed and retention is limited. |
| TPR-07 | **The AI transcription contract allowed model training** | An amendment to prohibit training and require US-only processing is a condition of approval. |
| TPR-11 | **Contractor technicians share accounts** | Two generic remote-support accounts with no session recording. Access suspended until named accounts with MFA are issued. |

## Deliverables
| Deliverable | File |
|---|---|
| ✅ Executive summary for leadership | [executive-summary.md](executive-summary.md) |
| ✅ Vendor register (12 vendors) | [vendor-register.md](vendor-register.md) |
| ✅ Vendor reviews with decisions and conditions | [vendor-reviews.md](vendor-reviews.md) |
| ✅ Interactive dashboard | [Live site](https://ebalogungrc.github.io/GRC---PORTFOLIO/projects/third-party-risk/) |
| ✅ Register export | [CSV](../../downloads/05-vendor-reviews.csv) |

## Method
1. Classify each vendor with the inherent-risk questionnaire to set its tier.
2. Collect assurance: SOC 2 Type II, ISO certificates, SIG responses, pen-test summaries.
3. Review SOC reports for opinion, exceptions, period coverage, bridge letters and CUECs.
4. Check contracts for BAA, breach notice, audit rights and data location terms.
5. Rate residual risk and record a decision with conditions and an owner.
6. Schedule the next review by tier and track conditions to closure.

### Tiering
| Tier | Profile | Reassessment |
|---|---|---|
| 1 · Critical | PHI at scale or production access; hard to replace | Annual |
| 2 · High | PHI or employee PII, limited access | Every 2 years |
| 3 · Moderate | Limited personal data, low integration | At renewal |
| 4 · Low | No sensitive data | At renewal |

## Connected workstreams
- [Enterprise Cybersecurity Risk Assessment](../risk-assessment/README.md)
- [Vulnerability Management & POA&M](../vulnerability-management/README.md)
- [NIST CSF 2.0 Gap Assessment](../gap-assessment/README.md)

## Reflection
**Why tier vendors?**  
There are 62 vendors and not enough time to review all of them deeply. Tiering by data and access puts the effort where a breach would hurt most.

**What do you look for in a SOC 2 report?**  
The auditor's opinion, exceptions, the period covered, any bridge letter for the gap, and the CUECs, which are the controls NovaCare must run on its side.

**Why approve vendors with conditions instead of rejecting them?**  
Many vendors are hard to replace. Conditions with an owner and a deadline reduce the risk while keeping the business running.

**What would you improve?**  
Continuous monitoring between reviews, such as breach alerts and certificate expiry tracking, instead of relying only on annual reviews.
