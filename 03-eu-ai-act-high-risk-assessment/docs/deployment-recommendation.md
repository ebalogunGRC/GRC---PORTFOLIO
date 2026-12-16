# EU AI Act compliance assessment: TalentMatch AI candidate screening system

[← Project README](../README.md)

**Prepared by:** Emmanuel Balogun, GRC Analyst · **For:** TalentMatch AI leadership and Head of Legal · **Status:** Recommendation for decision

## Executive summary
The candidate screening system is a **high-risk AI system** under Annex III point 4(a) of the EU AI Act, and the Article 6(3) exception does not apply because it profiles people and shapes who gets interviewed. Today it meets none of the core high-risk requirements in full. Its human oversight is symbolic, and its design creates a real risk of indirect discrimination through proxy features and biased training data. **I recommend that it is not approved in its current form.** A limited, monitored pilot can be approved once the 10 conditions below are met. The obligations apply from 2 December 2027, but the harm to candidates is happening now.

## 1. System description
- **Purpose:** score (0–100), rank and shortlist job candidates for recruiters at 150+ EU client companies.
- **Architecture:** transformer-based NLP extracts skills and experience from CVs; XGBoost produces a job-fit score.
- **Training data:** 5 million historical applications labelled with hire outcomes.
- **Performance:** 78% agreement with human recruiter decisions; SHAP explanations available but not shown to users.

## 2. Risk classification
**High-risk**, Annex III 4(a). See [classification](classification.md).

## 3. Requirements analysis
| Requirement | Current state | Gap | Remediation |
|---|---|---|---|
| Art. 9 Risk management | None documented | No rights-focused risk process | Continuous AI risk process per release |
| Art. 10 Data governance | Historical hire labels | Biased labels; proxy features; no bias tests | Bias testing by group; remove proxies; retrain |
| Art. 11 Technical documentation | Not described | No Annex IV file | Build Annex IV file |
| Art. 12 Record keeping | Not described | No scoring logs | Log every score with model version |
| Art. 13 Transparency | SHAP exists | No instructions for use | Publish instructions incl. limits and group metrics |
| Art. 14 Human oversight | Ranked list, top 20 highlighted | Symbolic | Interface and process redesign |
| Art. 15 Accuracy, robustness, cybersecurity | 78% agreement | Wrong metric; no robustness or security tests | Job-relevant metrics by group; adversarial testing |

Full detail: [requirements gap analysis](requirements-gap-analysis.md).

## 4. Fundamental rights impact
Non-discrimination and equality are at **high** risk; the right to an effective remedy is at **high** risk because candidates can't see or challenge their score. See [fundamental rights impact](fundamental-rights-impact.md).

## 5. Human oversight evaluation
**Symbolic.** 45 seconds per decision, top-20 anchoring, no reasons shown. See [human oversight evaluation](human-oversight-evaluation.md).

## 6. Recommendation
☐ APPROVE for deployment  
☐ APPROVE with conditions  
☒ **DO NOT APPROVE until the conditions below are met**  
☐ PROHIBIT

**Why not prohibit:** the system is not a prohibited practice, and screening thousands of CVs has a real benefit to recruiters and to candidates who get faster responses. The problems are fixable.  
**Why not approve with conditions now:** the discrimination risk is unmeasured. Approving before any bias testing would mean experimenting on real candidates.

## 7. Conditions for a limited pilot
1. **Bias testing completed** by sex, age band and ethnicity, with no group below 80% of the highest group's selection rate, or a documented, job-related justification.
2. **Proxy features removed or neutralized**: company names, university names, location; years of experience capped.
3. **Model retrained** on outcomes linked to job performance, with results documented.
4. **Interface redesigned**: score bands instead of a top-20 highlight; plain-language reasons for each score.
5. **Rejection reasons required** from recruiters for candidates in the top two bands.
6. **Candidate notice and explanation**: candidates told AI is used and offered an explanation and a human review on request (Art. 86; GDPR Art. 22).
7. **Logging in place**: every scoring run logged with model version, kept at least 6 months and available to deployers.
8. **Technical documentation and instructions for use** completed (Annex IV; Art. 13).
9. **Recruiter training** on the system's limits and automation bias (Art. 4).
10. **Pilot limits**: 5 clients, 3 months, monthly bias and override reports to the AI risk committee, and a stop rule if any group's selection rate falls below the 80% threshold.

## 8. Monitoring after approval
- **Monthly during the pilot, quarterly after:** selection rates by group, override rate, time per decision, complaints and appeals.
- **Re-assessment** at every model retrain or new feature, and before full launch.
- **Incident reporting:** systematic exclusion of a group is treated as a serious incident (Art. 73).
- **Readiness for 2 December 2027:** QMS, conformity assessment, declaration, CE marking and registration completed before that date.
