# EU AI Act High-Risk Assessment — TalentMatch AI

An assessment of an AI candidate-screening system under the EU AI Act, written as if a regulator were about to review it. It classifies the system, maps the obligations, tests the company's claims, judges whether human oversight is real, and makes a deployment decision.

**Author:** Emmanuel Balogun · GRC Analyst · [LinkedIn](https://www.linkedin.com/in/emmanuel-balogun-616a0137a) · [← All projects](../README.md#case-studies)


---

## Results at a glance

| Question | Answer |
|---|---|
| **Classification** | **High-risk.** Annex III, point 4(a): AI used to filter applications and evaluate candidates. It also profiles people, so the Article 6(3) exception cannot apply. |
| **Requirements met today** | 1 of 8 core requirements partly met (explainability through SHAP). 7 have significant gaps. |
| **Human oversight** | **Symbolic.** Recruiters spend about 45 seconds per decision and rarely look beyond the AI's top 20. |
| **Biggest rights risk** | Indirect discrimination through proxy features (company names, universities, location, career gaps) and biased historical hiring data. |
| **Decision** | **Do not approve in its current form.** Approve a limited pilot only after 10 conditions are met. |

> **Timing:** the 2026 AI Omnibus moved the Annex III high-risk obligations from 2 August 2026 to **2 December 2027**. TalentMatch has a window to fix this before the obligations apply, but its 150 clients are already using the system on real candidates.

---

## The scenario

| | |
|---|---|
| **Company** | TalentMatch AI (fictional), Amsterdam |
| **Product** | AI candidate screening and ranking, SaaS for 150+ EU enterprise clients |
| **How it works** | Reads job descriptions and CVs, extracts skills, scores job fit 0–100, ranks candidates, suggests interview shortlists |
| **Model** | Transformer NLP plus XGBoost scoring, trained on 5 million historical applications and hire outcomes |
| **Features** | Skills, years of experience, education, job titles, company names |
| **Performance** | 78% agreement with human recruiter decisions; SHAP explanations available |

**What the company claims:**
1. "Human recruiters make all final decisions."
2. "The AI only assists, it doesn't decide."
3. "We don't use protected characteristics."
4. "Our system is unbiased because we removed names and photos."

---

## How I approached it

1. **Classified the system** against Article 6, Annex III and the Article 6(3) exception.
2. **Identified who is who.** TalentMatch is the *provider*; its 150 clients are *deployers*. They carry different obligations.
3. **Mapped the 8 core requirements** (Articles 9–15) and the provider duties, and rated the current state of each.
4. **Tested each business claim** against how the system is actually used.
5. **Assessed fundamental rights**, focusing on non-discrimination, privacy and the right to an explanation.
6. **Judged human oversight** as meaningful, partly meaningful or symbolic.
7. **Made a decision** and listed the conditions that would change it.

---

## Deliverables

| Deliverable | File |
|---|---|
| ✅ Risk classification justification | [docs/classification.md](docs/classification.md) |
| ✅ Requirements mapping with gap analysis | [docs/requirements-gap-analysis.md](docs/requirements-gap-analysis.md) |
| ✅ Fundamental rights impact assessment | [docs/fundamental-rights-impact.md](docs/fundamental-rights-impact.md) |
| ✅ Human oversight evaluation | [docs/human-oversight-evaluation.md](docs/human-oversight-evaluation.md) |
| ✅ Deployment recommendation with conditions | [docs/deployment-recommendation.md](docs/deployment-recommendation.md) |
| ✅ Reflection questions answered | [docs/reflection.md](docs/reflection.md) |
| 🎥 5-minute video: why I wouldn't deploy yet | [Script](docs/video-walkthrough-script.md) · video link: *add when recorded* |

---

## Self-check against the success criteria

| Criterion | How this assessment meets it |
|---|---|
| Clear classification with reasoning | Annex III 4(a), plus why the 6(3) exception fails (profiling, material influence on outcome) |
| Fundamental rights analyzed | Specific rights (non-discrimination, data protection, effective remedy) with specific harms and who is affected |
| Human oversight critically evaluated | Rated symbolic, with the evidence: 45 seconds per decision, top-20 anchoring, no reasons shown |
| Business claims challenged | All 4 claims tested; none holds as stated |
| Clear recommendation | Do not approve now; 10 conditions for a limited pilot |
| Proportionality considered | Efficiency gains weighed against harm to tens of thousands of candidates a year |

---

*Removing names and photos does not remove bias. A model learns from the decisions it is trained on.*

<sub>Scenario adapted from an open practice exercise ([source](https://github.com/taimurijlal/GRCProjects/tree/main/03-eu-ai-act-high-risk-assessment)). Companies are fictional.</sub>
