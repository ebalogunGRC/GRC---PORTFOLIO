# Requirements mapping and gap analysis

[← Project README](../README.md)

Rating: 🟢 met · 🟡 partly met · 🔴 not met. "Current state" is based on the facts in the brief; where the brief is silent, I assumed the control does not exist until evidence shows otherwise.

| Requirement | Article | Current state | Gap | Rating | Remediation |
|---|---|---|---|---|---|
| Risk management system | 9 | No documented AI risk management process | No identification of risks to fundamental rights, no testing against them, no residual risk sign-off | 🔴 | Set up a continuous AI risk process covering bias, accuracy, misuse and automation bias; review each model release |
| Data and data governance | 10 | Trained on 5M historical applications with hire outcomes | Historical hires reflect past human bias; no documented bias examination; features include likely proxies | 🔴 | Document data sources and gaps; test for bias by sex, age and ethnicity (Art. 10(5) allows special-category data for this, with safeguards); remove or neutralize proxy features |
| Technical documentation | 11, Annex IV | Not described | No Annex IV file covering design, data, metrics, limits, oversight measures | 🔴 | Build the Annex IV file before the conformity assessment |
| Record-keeping (logs) | 12, 19 | Not described | Need automatic logs of each scoring run, inputs, model version and outputs, kept at least 6 months | 🔴 | Log every score with model version and input reference; give deployers access to their logs |
| Transparency to deployers | 13 | SHAP values available | No instructions for use explaining purpose, accuracy, known biases, and how to interpret scores | 🟡 | Publish instructions for use, including performance by group and what scores must not be used for |
| Human oversight | 14 | Recruiters see a ranked list; top 20 highlighted | Design invites automation bias; no reasons shown for low ranks; no way to flag a wrong score | 🔴 | Redesign the interface (see [oversight evaluation](human-oversight-evaluation.md)) |
| Accuracy, robustness | 15 | "78% agreement with recruiters" | Agreement with past human decisions is not accuracy; no error rates by group; no robustness testing | 🔴 | Define job-relevant performance metrics; report them by group; test against manipulated CVs (keyword stuffing) |
| Cybersecurity | 15 | Not described | No evidence of protection against data poisoning or prompt and input manipulation | 🔴 | Threat-model the pipeline; test adversarial inputs; protect training data integrity |
| Quality management system | 17 | Not described | No documented QMS | 🔴 | Write a QMS covering design control, testing, data management, post-market monitoring |
| Conformity, CE, registration | 43, 47–49 | Not started | Needed before placing on the market after the obligations apply | 🔴 | Internal-control conformity assessment (Annex VI); declaration; CE marking; EU database registration |
| Post-market monitoring | 72 | Not described | No ongoing monitoring of drift or bias in live use | 🔴 | Quarterly bias and performance reports from live data |
| Serious incident reporting | 73 | Not described | No process | 🔴 | Define what counts as a serious incident (e.g. systematic exclusion of a group) and the reporting route |

**Summary:** 1 of 12 obligations is partly met (transparency, through SHAP). None is fully met.

## Testing the business claims

| Claim | Finding |
|---|---|
| "Human recruiters make all final decisions." | **Technically true, practically misleading.** Recruiters decide among the candidates the AI puts in front of them. Candidates ranked low are effectively rejected by the system. |
| "The AI only assists, it doesn't decide." | **False in effect.** The ranking determines who is seen. The Act classifies filtering and evaluation tools as high-risk for exactly this reason. |
| "We don't use protected characteristics." | **Misleading.** Company names, university names, location, years of experience and career gaps can stand in for ethnicity, social background, age and sex. |
| "Unbiased because we removed names and photos." | **Not supported.** Bias comes from the training labels (who was hired before) and from proxy features. No bias test results are provided. |
