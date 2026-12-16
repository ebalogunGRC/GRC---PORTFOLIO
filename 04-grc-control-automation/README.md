# GRC Control Automation — Privileged Access Review at DataStream Technologies

A redesign of a quarterly, spreadsheet-based privileged access review into a continuous, automated control. It includes a working proof-of-concept script that runs five detection rules and produces audit evidence.

**Author:** Emmanuel Balogun · GRC Analyst · [LinkedIn](https://www.linkedin.com/in/emmanuel-balogun-616a0137a) · [← All projects](../README.md#case-studies)


---

## Results at a glance

| | Manual (today) | Automated (design) |
|---|---|---|
| **How often access is checked** | Every 90 days | Daily, plus real time for new admin grants |
| **Time a leaver can keep admin access** | Up to 90 days | Under 24 hours, then auto-disabled |
| **Data used** | Spreadsheet exported once, stale immediately | Pulled from source systems each run |
| **Manager non-response** | Treated as approval | Access is revoked if not approved in 48 hours |
| **Evidence for auditors** | Emails and spreadsheets | Hashed inputs, rule results and ticket history for every run |

**Proof of concept:** [`automation/access_review.py`](automation/access_review.py) found **9 issues in 8 privileged accounts** in the sample data, including 2 terminated employees who still had production admin access. [See the output](automation/output/run-log.txt).

---

## The scenario

| | |
|---|---|
| **Company** | DataStream Technologies (fictional), financial services SaaS |
| **Infrastructure** | AWS multi-account, Kubernetes; 120 engineers in 8 teams |
| **Compliance** | SOC 2 Type II, PCI DSS |
| **Problem** | The privileged access review failed in the last two audits |
| **Control** | Privileged access review: SOC 2 CC6.1–CC6.3; PCI DSS v4.0.1 7.2.4, 8.2.5, 8.2.6 |

---

## How I approached it

1. **Started with the control's intent**, not the quarterly task. The goal is that only the right people hold privileged access, at all times. The review is just one way of checking that.
2. **Mapped the 8 manual steps** and how each one fails.
3. **Designed an automated flow**: collect from source systems, match identities to HR, run rules, act, and keep evidence.
4. **Wrote 8 detection rules** and built 5 of them into a working script.
5. **Designed the evidence** an auditor would sample.
6. **Kept a human where judgment is needed**, and said why.
7. **Wrote down the residual risk** that automation doesn't remove.

---

## Deliverables

| Deliverable | File |
|---|---|
| ✅ Control intent analysis | [docs/control-intent.md](docs/control-intent.md) |
| ✅ Current-state failure mode analysis | [docs/failure-mode-analysis.md](docs/failure-mode-analysis.md) |
| ✅ Automated solution architecture diagram | [docs/architecture.md](docs/architecture.md) |
| ✅ Detection rules specification (8 rules) | [docs/detection-rules.md](docs/detection-rules.md) |
| ✅ Evidence generation design | [docs/evidence-design.md](docs/evidence-design.md) |
| ✅ Manual vs automated comparison | [docs/manual-vs-automated.md](docs/manual-vs-automated.md) |
| ✅ Residual risk assessment | [docs/residual-risk.md](docs/residual-risk.md) |
| ✅ Implementation approach | [docs/implementation-plan.md](docs/implementation-plan.md) |
| ✅ Working proof of concept | [automation/](automation/README.md) |
| ✅ Reflection questions answered | [docs/reflection.md](docs/reflection.md) |
| 🎥 5-minute demo of the automation flow | [Script](docs/video-walkthrough-script.md) · video link: *add when recorded* |

---

## Self-check against the success criteria

| Criterion | How this design meets it |
|---|---|
| Control intent understood | Defined as "only the right people hold privileged access, all the time", with 4 measurable objectives |
| Failure points identified | 8 manual steps, each with its failure mode and how long it goes unnoticed |
| Automation is meaningful | Detects leavers within a day and revokes unapproved access, which the manual process cannot do |
| Manual elements justified | 5 judgment calls stay with humans, each with a reason |
| Evidence design included | Every run produces hashed inputs, population counts and rule results |
| Residual risk documented | 6 residual risks with mitigations and ratings |

---

*A control that runs four times a year and fails silently isn't a control. It's a calendar reminder.*

<sub>Scenario adapted from an open practice exercise ([source](https://github.com/taimurijlal/GRCProjects/tree/main/04-grc-control-automation)). Companies are fictional.</sub>
