# ISO 27001:2022 Statement of Applicability — CloudNative Analytics Ltd

A risk-driven Statement of Applicability (SoA) for all 93 ISO/IEC 27001:2022 Annex A controls. It includes only the controls the business needs, excludes the ones it doesn't, and defends each exclusion the way I would to a certification auditor.

**Author:** Emmanuel Balogun · GRC Analyst · [LinkedIn](https://www.linkedin.com/in/emmanuel-balogun-616a0137a) · [GRC portfolio](https://ebalogungrc.github.io/GRC---PORTFOLIO/)

> Exercise brief: Project 02 in [taimurijlal/GRCProjects](https://github.com/taimurijlal/GRCProjects/tree/main/02-iso27001-statement-of-applicability). [← All projects](../README.md). The scenario below comes from that brief.

---

## Results at a glance

| Theme | Total | Applicable | Excluded | Implemented | Partial | Planned |
|---|---|---|---|---|---|---|
| 5. Organizational | 37 | 37 | 0 | 20 | 15 | 2 |
| 6. People | 8 | 8 | 0 | 8 | 0 | 0 |
| 7. Physical | 14 | 5 | 9 | 5 | 0 | 0 |
| 8. Technological | 34 | 33 | 1 | 21 | 9 | 3 |
| **Total** | **93** | **83** | **10** | **54** | **24** | **5** |

- **10 controls excluded**, each with a full auditor defence: 9 physical controls (no premises) and 8.30 Outsourced development (no outsourcing).
- **Every included control links to a risk** in the company's risk assessment.
- **Status is honest.** 29 of the 83 applicable controls are not yet fully in place, including the treatment for the only Critical risk (cloud misconfiguration).

---

## The scenario

| | |
|---|---|
| **Company** | CloudNative Analytics Ltd (fictional) |
| **Business** | B2B SaaS data analytics platform, API-only product |
| **People** | 85 employees, fully remote since founding |
| **Infrastructure** | 100% AWS (eu-west-1); no offices, data centers or server rooms |
| **Customers** | 200+ enterprise clients that require ISO 27001 certification |
| **Goal** | ISO 27001:2022 certification within 6 months |
| **Other facts** | Company-managed laptops; AWS KMS for keys; no mobile app; no outsourced development |

### Risk assessment

| ID | Risk | Likelihood | Impact | Level |
|---|---|---|---|---|
| R-001 | Unauthorized access to customer data | Medium | High | High |
| R-002 | Employee laptop theft or loss | Medium | Medium | Medium |
| R-003 | Cloud misconfiguration | High | High | **Critical** |
| R-004 | Insider threat | Low | High | Medium |
| R-005 | Third-party breach (AWS) | Low | Critical | High |
| R-006 | Business continuity failure | Low | High | Medium |

---

## How I built it

1. **Read every Annex A control** across the four themes: Organizational (37), People (8), Physical (14), Technological (34).
2. **Asked one question per control:** does this protect something CloudNative Analytics actually has? If yes, it is included and linked to the risk it treats. If no, it is excluded and defended.
3. **Built the SoA:** applicability, justification, linked risks, honest status, evidence reference and owner for all 93 controls.
4. **Defended each exclusion** with business context, evidence, alternative controls, likely auditor questions and triggers for re-evaluation.
5. **Mapped alternative measures** so no risk is left uncovered by an exclusion.
6. **Rated status from evidence only.** If the evidence could not be produced on request, the control is Partially implemented or Planned, not Implemented.

---

## Deliverables

| Deliverable | File |
|---|---|
| ✅ Complete Statement of Applicability (all 93 controls) | [soa/statement-of-applicability.md](soa/statement-of-applicability.md) · [CSV](soa/statement-of-applicability.csv) |
| ✅ Detailed exclusion justifications (10, minimum was 5) | [exclusions/](exclusions/README.md) |
| ✅ Alternative measures mapping | [docs/alternative-measures.md](docs/alternative-measures.md) |
| ✅ Risk-to-control traceability matrix | [docs/risk-traceability-matrix.md](docs/risk-traceability-matrix.md) |
| ✅ Evidence reference index | [docs/evidence-index.md](docs/evidence-index.md) |
| ✅ Auditor challenge preparation (Q&A) | [docs/auditor-challenge-qa.md](docs/auditor-challenge-qa.md) |
| ✅ SoA summary | [docs/soa-summary.md](docs/soa-summary.md) |
| ✅ Reflection questions answered | [docs/reflection.md](docs/reflection.md) |
| 🎥 5-minute walkthrough of the most controversial exclusion (7.5) | [Script](docs/video-walkthrough-script.md) · video link: *add when recorded* |

---

## Self-check against the success criteria

| Criterion | How this SoA meets it |
|---|---|
| Risk-driven inclusions | All 83 included controls link to at least one of R-001 to R-006 ([matrix](docs/risk-traceability-matrix.md)) |
| Defended exclusions (minimum 5) | 10 exclusions, each with context, evidence, alternatives, Q&A and triggers |
| Honest status | Every Implemented control has an evidence reference; 29 controls marked Partial or Planned |
| Alternative measures documented | Every excluded control maps to the controls that carry its risk |
| Anticipated auditor pushback | Likely questions answered for every exclusion and for the SoA overall |
| Business context clear | Physical controls that protect premises are excluded; those that protect laptops in homes are kept |

### Avoiding the red flags
- **Not everything is applicable:** 10 controls are excluded.
- **No generic justifications:** each one names the business fact and the risk.
- **Not everything is implemented:** 24 partial and 5 planned.
- **Physical controls for a cloud-only company:** only the five that protect laptops are kept, and the [alternative measures](docs/alternative-measures.md) page explains why.

---

## Key decisions

- **Excluded 7.1–7.6, 7.8, 7.11, 7.12.** These protect premises and fixed equipment the company doesn't have. AWS covers its own data centers, and we verify that through its SOC 2 report under 5.19 and 5.23.
- **Kept 7.7, 7.9, 7.10, 7.13, 7.14.** Each of the 85 employees keeps a company laptop at home, and those laptops are physical assets.
- **Kept 8.24 Cryptography** even though AWS KMS generates the keys. Key policies, rotation and decrypt rights are still our responsibility.
- **Excluded 8.30 Outsourced development.** All code is written by employees. Open-source risk is handled by 5.21 and 8.28 instead.
- **Marked 8.14 Redundancy as Partially implemented.** The platform is multi-AZ but runs in a single region, which leaves R-006 partly open.

---

## Repository layout

```
README.md                         This page
soa/
  statement-of-applicability.md   All 93 controls, by theme
  statement-of-applicability.csv  Same data, sortable
exclusions/
  README.md                       Index of the 10 exclusions
  7-1-...md … 8-30-...md          One defence document per exclusion
docs/
  soa-summary.md                  Summary in the standard template
  risk-traceability-matrix.md     Risks → controls, plus open gaps
  alternative-measures.md         Where each excluded control's risk goes
  evidence-index.md               32 evidence references
  auditor-challenge-qa.md         Prepared answers to auditor challenges
  reflection.md                   Answers to the 5 reflection questions
  video-walkthrough-script.md     Script for the 5-minute video
```

---

*ISO 27001 is not about doing every control. It is about proportionate, defensible security that fits how the business actually works.*
