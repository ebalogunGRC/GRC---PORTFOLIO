# GRC Projects: Decisions Under Real Constraints

Five governance, risk and compliance projects, each built around a realistic company with real constraints. Every project makes a decision, defends it, and is honest about the risk that remains.

**Emmanuel Balogun** · GRC Analyst · [LinkedIn](https://www.linkedin.com/in/emmanuel-balogun-616a0137a) · [Main GRC portfolio (NovaCare)](https://ebalogungrc.github.io/GRC---PORTFOLIO/)

> These projects complete the five exercises in [taimurijlal/GRCProjects](https://github.com/taimurijlal/GRCProjects). The scenarios come from those briefs. All companies are fictional.

---

## The projects

| # | Project | Framework | The decision | Key result |
|---|---|---|---|---|
| 01 | [PCI DSS Network Segmentation Review](01-pci-dss-network-segmentation/) | PCI DSS v4.0.1 | Does the segmentation really reduce scope? | **No.** The true CDE spans all 4 zones; 7 findings, 3 High |
| 02 | [ISO 27001 Statement of Applicability](02-iso27001-statement-of-applicability/) | ISO/IEC 27001:2022 | Which of the 93 controls apply, and can the exclusions be defended? | 83 apply, 10 excluded with full defences, status rated honestly |
| 03 | [EU AI Act High-Risk Assessment](03-eu-ai-act-high-risk-assessment/) | EU AI Act | Should an AI candidate-screening tool be deployed? | **Not yet.** High-risk; oversight is symbolic; 10 conditions for a pilot |
| 04 | [GRC Control Automation](04-grc-control-automation/) | SOC 2, PCI DSS | How do we stop failing the privileged access review? | Continuous design + working script that found 9 issues in 8 admin accounts |
| 05 | [Risk Acceptance Documentation](05-risk-acceptance-documentation/) | Enterprise risk, PCI DSS | Should the CFO accept a shared admin password risk? | Staged fix: $170K now against an expected loss of $2.4–4.2M a year |

---

## What each project includes

Every folder follows the same structure:

```
README.md          The scenario, results at a glance, approach, deliverables and a self-check
docs/              The deliverables: the documents a GRC team would actually hand over
docs/reflection.md Answers to the project's reflection questions
docs/video-walkthrough-script.md   Script for the 5-minute walkthrough video
```

Project 04 also has an [`automation/`](04-grc-control-automation/automation/) folder with a Python proof of concept you can run.

---

## How I approach GRC work

| Weak GRC work | What these projects do instead |
|---|---|
| Accepts documentation at face value | Tests every claim against evidence (Projects 01, 03) |
| Includes every control "to be safe" | Includes what the business needs and defends what it excludes (Project 02) |
| Marks controls "implemented" when they're aspirational | Rates status only from evidence (Projects 02, 04) |
| Says "risk is low" | Shows the likelihood factors and builds impact in dollars (Project 05) |
| Recommends "fix it" | Gives specific, owned, dated actions, and states the residual risk (all) |
| Digitizes a spreadsheet | Redesigns the control around its intent (Project 04) |

---

## Skills shown

- **Frameworks:** PCI DSS v4.0.1, ISO/IEC 27001:2022, EU AI Act, SOC 2, NIST
- **Risk:** likelihood and impact assessment, quantified loss estimates, risk acceptance, residual risk
- **Audit readiness:** scoping, evidence design, anticipating auditor and QSA questions
- **Communication:** writing for executives, plain-language risk statements, decision documents
- **GRC engineering:** control automation design, detection rules, Python

---

*Compliance is not about diagrams or checklists. It's about whether the argument still stands when something goes wrong.*
