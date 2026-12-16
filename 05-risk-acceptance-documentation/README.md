# Risk Acceptance — Shared Admin Account in FinanceFlow's Payment Reconciliation System

A risk acceptance a CFO can read, understand and sign. It explains a technical gap in plain language, puts a dollar figure on it with the reasoning shown, honestly rates the controls in place, offers real options, and sets conditions and review dates.

**Author:** Emmanuel Balogun · GRC Analyst · [LinkedIn](https://www.linkedin.com/in/emmanuel-balogun-616a0137a) · [← All projects](../README.md#case-studies)


---

## Results at a glance

| | |
|---|---|
| **The gap** | One shared database admin password, known by 15 people, unchanged for 18 months, stored in a config file, with no database logging. The system handles $2B a year and card data. |
| **Likelihood (12 months)** | **Moderate-High**, estimated 20–35% |
| **Impact if it happens** | **$10–15M most likely** (range $5–20M), built up from 6 cost drivers |
| **Expected annual loss today** | About **$2.4–4.2M a year** (likelihood × impact) |
| **Recommendation** | **Option E: staged fix.** Quick fixes in 2 weeks, partial remediation in 90 days ($170K), full replacement budgeted for FY2027 |
| **Important** | A signed risk acceptance does **not** make FinanceFlow PCI DSS compliant. The shared account and hard-coded password break PCI requirements and must be reported to the assessor. |

---

## The scenario

| | |
|---|---|
| **Company** | FinanceFlow Inc. (fictional), B2B payment processing; 400 employees; $50M ARR |
| **Compliance** | SOC 2 Type II, PCI DSS Level 2 |
| **System** | PaymentReconciler v3.2 (internal), Oracle 12c database with cardholder data, inside the PCI CDE |
| **The gap** | Shared service account with DB admin rights; password unchanged 18 months; 15 people know it; stored in a config file; app logs only, no DB query logs |
| **Constraints** | Replacement takes 12–18 months; no budget this year; a previous modernization failed; the CFO owns the system |

---

## How I approached it

1. **Translated the vulnerability into business risk:** what could happen to money, customers and compliance, in words a CFO uses.
2. **Assessed likelihood from evidence** (who knows the password, where it's stored, what would detect misuse) instead of saying "Low".
3. **Built the impact estimate bottom-up** from 6 cost drivers, with every assumption written down.
4. **Rated the existing controls honestly.** Network segmentation helps; the rest is weaker than it looks.
5. **Gave the business 5 options** with cost, time and residual risk, including one the brief didn't list.
6. **Wrote the formal acceptance** with conditions that make it void if they aren't met.

---

## Deliverables

| Deliverable | File |
|---|---|
| ✅ Risk description in plain language | [docs/risk-description.md](docs/risk-description.md) |
| ✅ Likelihood assessment with evidence | [docs/likelihood-and-impact.md](docs/likelihood-and-impact.md#likelihood) |
| ✅ Impact assessment with dollar estimates | [docs/likelihood-and-impact.md](docs/likelihood-and-impact.md#impact) |
| ✅ Compensating controls evaluation (honest) | [docs/compensating-controls.md](docs/compensating-controls.md) |
| ✅ Options analysis (5 options) | [docs/options-analysis.md](docs/options-analysis.md) |
| ✅ Formal risk acceptance document | [docs/risk-acceptance-RA-2026-017.md](docs/risk-acceptance-RA-2026-017.md) |
| ✅ Conditions and review schedule | [docs/conditions-and-review.md](docs/conditions-and-review.md) |
| ✅ Reflection questions answered | [docs/reflection.md](docs/reflection.md) |
| 🎥 5-minute presentation to the CFO | [Script](docs/video-walkthrough-script.md) · video link: *add when recorded* |

---

## Self-check against the success criteria

| Criterion | How this document meets it |
|---|---|
| Plain language | Written for a CFO; every technical term is explained or replaced |
| Specific, not vague | Dollar ranges, percentages, named roles, dates and deadlines |
| Honest about controls | Each existing control rated, with what it does *not* do |
| Options presented | 5 options with cost, time, residual risk and expected loss |
| Residual risk clear | States what still can't be detected or proven, even after the fixes |
| Conditions stated | 6 conditions; the acceptance is void if any is missed |

---

*A risk acceptance isn't a way to make a problem go away. It's a record that the right person understood the risk and chose to carry it, for a limited time, on stated conditions.*

<sub>Scenario adapted from an open practice exercise ([source](https://github.com/taimurijlal/GRCProjects/tree/main/05-risk-acceptance-documentation)). Companies are fictional.</sub>
