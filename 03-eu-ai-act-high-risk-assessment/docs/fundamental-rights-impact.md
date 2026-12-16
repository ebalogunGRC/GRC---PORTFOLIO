# Fundamental rights impact assessment

[← Project README](../README.md)

Private employers are not legally required to run a fundamental rights impact assessment under Article 27 (it applies to public bodies, providers of public services and some credit and insurance uses). I ran one anyway, because it is the clearest way to show what is at stake, and TalentMatch's clients will be asked about it.

## Who is affected and how many
- **150+ client companies**, each screening applicants for many roles.
- If each client screens even 500 applicants a year, that is **75,000+ people a year** ranked by the system. Most of them will never know a score was used.

## Rights affected

| Right (EU Charter) | How the system could harm it | Severity | Likelihood without changes |
|---|---|---|---|
| Non-discrimination (Art. 21) and equality between women and men (Art. 23) | Proxy features and biased training labels rank some groups lower: career gaps (often women and carers), years of experience (age), company and university names (ethnicity, social background), location (national origin) | **High**: loss of job opportunities, at scale | **High** |
| Protection of personal data (Art. 8) | Large-scale processing of CVs; possible solely automated rejection without human involvement (GDPR Art. 22) | Medium | Medium |
| Right to an effective remedy (Art. 47) | Candidates don't know a score was used, can't see why they ranked low, and have no route to challenge it | **High** | **High** |
| Freedom to choose an occupation (Art. 15) | Systematic low ranking across many employers using the same tool could shut a person out of a whole job market | High | Medium |

## Proxy discrimination analysis

| Feature | What it can stand in for | Test needed |
|---|---|---|
| Company names | Ethnicity, social network, region | Compare score distributions with and without the feature |
| University names | Social and economic background, nationality | Same, plus check against job-relevant skills |
| Years of experience | Age (older and younger candidates) | Cap the feature; test age-band outcomes |
| Career gaps (implied by dates) | Sex, caring responsibilities, disability, illness | Test whether gaps lower scores when skills are equal |
| Location | National origin, ethnicity | Remove unless the job requires it |

## Training data bias
The model learned from **who was hired before**. If past recruiters favoured certain schools, companies or profiles, the model learned to favour them too. The headline **78% agreement with human recruiters** then means the model copies past decisions, including their bias. It is evidence of consistency, not fairness.

## Mitigations required
1. Run adverse-impact testing by sex, age band and ethnicity (using Article 10(5) safeguards for special-category data). Flag any group whose selection rate falls below 80% of the highest group's rate.
2. Remove or neutralize the proxy features above unless a job-related need is proven.
3. Retrain on outcomes that reflect job performance, not just past hiring decisions.
4. Tell candidates that AI is used, and give them a way to ask for an explanation and a human review (Art. 86; GDPR Art. 22).
5. Publish bias test results to deployers in the instructions for use.

## Residual impact after mitigation
**Medium.** Bias testing reduces but cannot remove discrimination risk, especially for groups too small to measure. Ongoing monitoring is required.
